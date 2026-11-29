"""Apply one exact, cooperating writer's edit to a local Markdown TODO."""

import argparse
from contextlib import contextmanager
import errno
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import sys
import tempfile
from uuid import uuid4

if os.name == "nt":
    import ctypes
    from ctypes import wintypes
    import msvcrt


LOCK_NAME = ".TODO.md.lock"
BOM = b"\xef\xbb\xbf"
REPARSE_POINT = getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400)
HEADING = re.compile(rb"^( {0,3})(#{1,6})[ \t]+\S")
LIST_ITEM = re.compile(rb"^([ \t]*)([-+*]|[0-9]+[.)])[ \t]+\S")


class TransitionError(Exception):
    def __init__(self, status, message):
        super().__init__(message)
        self.status = status


def fail(status, message):
    raise TransitionError(status, message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def is_reparse(info):
    return bool(getattr(info, "st_file_attributes", 0) & REPARSE_POINT)


def local_root(root):
    if not root.is_absolute() or ".." in root.parts or str(root).startswith("\\\\"):
        fail("unsafe_path", "Use the absolute canonical local project directory.")
    if os.name == "nt":
        tail = str(root)[len(root.drive):]
        if ":" in tail or any(part.endswith((" ", ".")) for part in root.parts[1:]):
            fail("unsafe_path", "Windows path aliases and alternate streams are unsupported.")
        import ctypes

        if ctypes.windll.kernel32.GetDriveTypeW(str(root.anchor)) != 3:
            fail("unsupported", "Windows TODO transitions require a local fixed drive.")
    for directory in (root, *root.parents):
        info = directory.lstat()
        if not stat.S_ISDIR(info.st_mode) or is_reparse(info):
            fail("unsafe_path", "Project directory ancestry must be plain and local.")
    if root.resolve(strict=True) != root:
        fail("unsafe_path", "Use the resolved project directory.")
    return root


def plain_file(info):
    if not stat.S_ISREG(info.st_mode) or is_reparse(info) or info.st_nlink != 1:
        fail("unsafe_path", "TODO and guard must be regular, single-link local files.")
    return info


def same_file(path, info):
    return os.path.samestat(plain_file(path.lstat()), info)


def acquire(stream):
    try:
        if os.name == "nt":
            import msvcrt

            msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
        elif sys.platform.startswith("linux"):
            import fcntl

            fcntl.flock(stream.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        else:
            fail("unsupported", "No supported local TODO lock on this host.")
    except OSError as exc:
        if exc.errno in (errno.EACCES, errno.EAGAIN, errno.EWOULDBLOCK, errno.EDEADLK):
            fail("busy", "Another writer holds the queue guard.")
        fail("io_error", "Cannot acquire the local queue guard.")


@contextmanager
def queue_guard(path):
    try:
        plain_file(path.lstat())
    except FileNotFoundError:
        pass
    flags = os.O_CREAT | os.O_RDWR | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_BINARY", 0)
    with os.fdopen(os.open(path, flags, 0o600), "r+b", buffering=0) as stream:
        info = plain_file(os.fstat(stream.fileno()))
        if not same_file(path, info):
            fail("unsafe_path", "The guard path changed while opening it.")
        acquire(stream)
        if not same_file(path, info):
            fail("unsafe_path", "The stable queue guard was replaced.")
        if os.fstat(stream.fileno()).st_size == 0:
            stream.write(b"0")
        yield info


@contextmanager
def open_todo(path, *, for_write=False):
    info = plain_file(path.lstat())
    mode = os.O_RDWR if for_write else os.O_RDONLY
    flags = mode | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_BINARY", 0)
    with os.fdopen(os.open(path, flags), "rb") as stream:
        if not os.path.samestat(info, plain_file(os.fstat(stream.fileno()))):
            fail("unsafe_path", "The TODO path changed while opening it.")
        yield stream, info


def read_todo(path, *, for_write=False, with_access=False):
    with open_todo(path, for_write=for_write) as (stream, info):
        data = stream.read()
        security = access_identity(path, stream) if with_access else None
    return data, info, security


def fragment(value, name):
    if not isinstance(value, str) or "\0" in value:
        fail("invalid_edit", f"{name} must be UTF-8 text.")
    try:
        data = value.encode("utf-8")
    except UnicodeError:
        fail("invalid_edit", f"{name} must be UTF-8 text.")
    if b"\r" in data.replace(b"\r\n", b""):
        fail("invalid_edit", f"{name} must use LF or CRLF.")
    return data


def row_shape(line):
    heading = HEADING.match(line)
    if heading:
        return "heading", len(heading[1]), heading[2]
    item = LIST_ITEM.match(line)
    if item:
        return "list", len(item[1].expandtabs(4)), item[2]
    return None


def entry_end(lines, start, shape):
    kind, depth, _ = shape
    for index in range(start + 1, len(lines)):
        line = lines[index]
        if not line.strip():
            continue
        if kind == "heading":
            if HEADING.match(line):
                return index
        else:
            expanded = line.expandtabs(4)
            if len(expanded) - len(expanded.lstrip(b" ")) <= depth:
                return index
    return len(lines)


def end_marker(line):
    if line.endswith(b"\r\n"):
        return b"\r\n"
    return b"\n" if line.endswith(b"\n") else b""


def verify_endings(old, new, reference):
    if not new:
        return
    old_marks = [end_marker(line) for line in old]
    new_marks = [end_marker(line) for line in new]
    if old_marks == new_marks:
        return
    styles = set(old_marks) - {b""}
    if not styles:
        styles = {end_marker(reference)} - {b""}
    if len(styles) != 1 or new_marks[-1] != old_marks[-1] or set(new_marks) - {b""} != styles:
        fail("invalid_edit", "Replacement must preserve line-ending style and the passage boundary.")


def modify(snapshot, edit):
    try:
        snapshot.decode("utf-8")
    except UnicodeError:
        fail("invalid_edit", "TODO must be UTF-8.")
    if not isinstance(edit, dict) or set(edit) != {"task_row", "task_key", "before", "after"}:
        fail("invalid_edit", "Supply task_row, task_key, before and after.")
    row, key, before, after = (fragment(edit[name], name) for name in ("task_row", "task_key", "before", "after"))
    shape = row_shape(row)
    if not shape or not key or key not in row or b"\n" in row or b"\n" in key or not before:
        fail("invalid_edit", "Supply an exact Markdown task row, its stable key and a nonempty old passage.")

    bom = BOM if snapshot.startswith(BOM) else b""
    lines = snapshot[len(bom):].splitlines(keepends=True)
    entries = [index for index, line in enumerate(lines) if line.rstrip(b"\r\n") == row]
    if len(entries) != 1:
        fail("invalid_edit", "The exact task row must occur once.")
    first = entries[0]
    last = entry_end(lines, first, shape)
    old, new = before.splitlines(keepends=True), after.splitlines(keepends=True)
    matches = [i for i in range(first, last - len(old) + 1) if lines[i:i + len(old)] == old]
    if len(matches) != 1:
        fail("invalid_edit", "The exact whole-line passage must occur once within the task entry.")
    start = matches[0]
    if start == first and (not new or row_shape(new[0]) != shape or key not in new[0]):
        fail("invalid_edit", "The replacement must retain the task row shape and stable key.")
    verify_endings(old, new, lines[first])
    updated = lines[:start] + new + lines[start + len(old):]
    if entry_end(updated, first, shape) != last + len(new) - len(old):
        fail("invalid_edit", "Replacement would change the task-entry boundary.")
    return bom + b"".join(updated)


def fsync_parent(path):
    if os.name != "nt":
        fd = os.open(path.parent, os.O_RDONLY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)


class WindowsFileSecurity:
    OWNER_GROUP_DACL = 0x07
    LABEL_SECURITY_INFORMATION = 0x10
    ATTRIBUTE_SECURITY_INFORMATION = 0x20
    SCOPE_SECURITY_INFORMATION = 0x40
    NON_DACL_ACCESS = LABEL_SECURITY_INFORMATION | ATTRIBUTE_SECURITY_INFORMATION | SCOPE_SECURITY_INFORMATION
    SE_FILE_OBJECT = 1
    DACL_SECURITY_INFORMATION = 0x04
    UNPROTECTED_DACL_SECURITY_INFORMATION = 0x20000000
    SE_DACL_PROTECTED = 0x1000
    SE_DACL_AUTO_INHERITED = 0x0400
    SE_DACL_AUTO_INHERIT_REQ = 0x0100
    # Owner/group/DACL defaulting, DACL presence, and DACL inheritance controls.
    ACCESS_CONTROL_FLAGS = 0x150F
    GENERIC_WRITE = 0x40000000
    READ_CONTROL = 0x00020000
    WRITE_DAC = 0x00040000
    CREATE_NEW = 1
    FILE_ATTRIBUTE_NORMAL = 0x80
    ACL_SIZE_INFORMATION_CLASS = 2
    ACL_HEADER_SIZE = 8

    def __init__(self):
        advapi = ctypes.WinDLL("advapi32", use_last_error=True)
        kernel = ctypes.WinDLL("kernel32", use_last_error=True)
        handle, dword, pointer = wintypes.HANDLE, wintypes.DWORD, wintypes.LPVOID
        pointer_out = ctypes.POINTER(pointer)
        word, boolean = wintypes.WORD, wintypes.BOOL

        class SecurityAttributes(ctypes.Structure):
            _fields_ = [("length", dword), ("descriptor", pointer), ("inherit", boolean)]

        class AclSizeInformation(ctypes.Structure):
            _fields_ = [("ace_count", dword), ("bytes_in_use", dword), ("bytes_free", dword)]

        self.attributes = SecurityAttributes
        self.acl_size = AclSizeInformation
        self.get_security = self.bind(advapi.GetSecurityInfo, dword, handle, dword, dword,
                                      pointer_out, pointer_out, pointer_out, pointer_out, pointer_out)
        self.get_control = self.bind(advapi.GetSecurityDescriptorControl, boolean, pointer,
                                     ctypes.POINTER(word), ctypes.POINTER(dword))
        self.set_control = self.bind(advapi.SetSecurityDescriptorControl, boolean, pointer, word, word)
        self.sid_length = self.bind(advapi.GetLengthSid, dword, pointer)
        self.get_acl = self.bind(advapi.GetAclInformation, boolean, pointer, pointer, dword, dword)
        self.set_security = self.bind(advapi.SetSecurityInfo, dword, handle, dword, dword,
                                      pointer, pointer, pointer, pointer)
        self.set_file_security = self.bind(advapi.SetFileSecurityW, boolean, wintypes.LPCWSTR,
                                           dword, pointer)
        self.create_file = self.bind(kernel.CreateFileW, handle, wintypes.LPCWSTR, dword, dword,
                                      ctypes.POINTER(SecurityAttributes), dword, dword, handle)
        self.close_handle = self.bind(kernel.CloseHandle, boolean, handle)
        self.local_free = self.bind(kernel.LocalFree, handle, handle)

    @staticmethod
    def bind(function, result, *parameters):
        function.argtypes = parameters
        function.restype = result
        return function

    @contextmanager
    def descriptor(self, handle, *, check_non_dacl=False):
        descriptor, dacl, projected = wintypes.LPVOID(), wintypes.LPVOID(), wintypes.LPVOID()
        owner, group = wintypes.LPVOID(), wintypes.LPVOID()
        flags = self.OWNER_GROUP_DACL | (self.NON_DACL_ACCESS if check_non_dacl else 0)
        error = self.get_security(handle, self.SE_FILE_OBJECT,
                                  flags, ctypes.byref(owner), ctypes.byref(group), ctypes.byref(dacl),
                                  ctypes.byref(projected) if check_non_dacl else None,
                                  ctypes.byref(descriptor))
        if error:
            raise ctypes.WinError(error)
        try:
            control, revision = wintypes.WORD(), wintypes.DWORD()
            if not self.get_control(descriptor, ctypes.byref(control), ctypes.byref(revision)):
                raise ctypes.WinError(ctypes.get_last_error())
            if not (owner and group and dacl):
                fail("unsupported", "Cannot preserve a missing owner, group, or absent or null DACL.")
            # These access-related projections require READ_CONTROL and exclude audit entries.
            # Do not stage data if we cannot preserve an explicit label, claim, or policy.
            if projected and self.acl_details(projected).ace_count:
                fail("unsupported", "Cannot preserve a mandatory label, resource claim, or central access policy.")
            yield descriptor, owner, group, dacl, control.value
        finally:
            self.local_free(descriptor)

    def acl_details(self, acl):
        size = self.acl_size()
        if not self.get_acl(acl, ctypes.byref(size), ctypes.sizeof(size), self.ACL_SIZE_INFORMATION_CLASS):
            raise ctypes.WinError(ctypes.get_last_error())
        return size

    def identity(self, handle):
        with self.descriptor(handle, check_non_dacl=True) as (_, owner, group, dacl, control):
            size = self.acl_details(dacl)
            acl = ctypes.string_at(dacl, size.bytes_in_use)
            # Retain revision and exact ordered ACEs, including opaque data and inheritance
            # flags. Ignore the ACL buffer capacity and its reserved fields.
            return (ctypes.string_at(owner, self.sid_length(owner)),
                    ctypes.string_at(group, self.sid_length(group)),
                    control & self.ACCESS_CONTROL_FLAGS, acl[0], size.ace_count,
                    acl[self.ACL_HEADER_SIZE:])

    def set_legacy_dacl(self, temporary, descriptor):
        if not self.set_file_security(str(temporary), self.DACL_SECURITY_INFORMATION, descriptor):
            raise ctypes.WinError(ctypes.get_last_error())

    def restore_stale_inheritance(self, temporary, stage_info, descriptor):
        # SetSecurityInfo can rederive inherited ACEs from the destination directory.
        # The older file API accepts the whole DACL and its auto-inheritance request.
        # Call it only on this empty, exclusive stage whose path still identifies its handle.
        local_root(temporary.parent)
        if not same_file(temporary, stage_info):
            fail("unsafe_path", "The staged path changed before restoring Windows access metadata.")
        inherit = self.SE_DACL_AUTO_INHERIT_REQ | self.SE_DACL_AUTO_INHERITED
        if not self.set_control(descriptor, inherit | self.SE_DACL_PROTECTED, inherit):
            raise ctypes.WinError(ctypes.get_last_error())
        self.set_legacy_dacl(temporary, descriptor)
        if not same_file(temporary, stage_info):
            fail("unsafe_path", "The staged path changed while restoring Windows access metadata.")

    def create_stage(self, temporary, source, security):
        with self.descriptor(msvcrt.get_osfhandle(source.fileno())) as (descriptor, _, _, dacl, control):
            protected = bool(control & self.SE_DACL_PROTECTED)
            restore_inheritance = bool(control & self.SE_DACL_AUTO_INHERITED)
            access = self.GENERIC_WRITE | self.READ_CONTROL
            if restore_inheritance and not protected:
                # Prevent parent inheritance while Windows creates the empty, exclusive stage.
                mask = self.SE_DACL_PROTECTED | self.SE_DACL_AUTO_INHERIT_REQ
                if not self.set_control(descriptor, mask, self.SE_DACL_PROTECTED):
                    raise ctypes.WinError(ctypes.get_last_error())
            if restore_inheritance:
                access |= self.WRITE_DAC
            attributes = self.attributes(ctypes.sizeof(self.attributes), descriptor, False)
            handle = self.create_file(str(temporary), access, 0, ctypes.byref(attributes),
                                      self.CREATE_NEW, self.FILE_ATTRIBUTE_NORMAL, None)
            if handle == wintypes.HANDLE(-1).value:
                raise ctypes.WinError(ctypes.get_last_error())
            fd = None
            stage_info = None
            try:
                fd = msvcrt.open_osfhandle(handle, os.O_WRONLY | os.O_BINARY)
                stage_info = plain_file(os.fstat(fd))
                if restore_inheritance and self.identity(handle) != security:
                    flags = self.DACL_SECURITY_INFORMATION
                    if not protected:
                        flags |= self.UNPROTECTED_DACL_SECURITY_INFORMATION
                    error = self.set_security(handle, self.SE_FILE_OBJECT, flags, None, None, dacl, None)
                    if error:
                        raise ctypes.WinError(error)
                    current = self.identity(handle)
                    if not protected and current != security and current[:2] == security[:2]:
                        self.restore_stale_inheritance(temporary, stage_info, descriptor)
                return fd
            except BaseException:
                if fd is None:
                    self.close_handle(handle)
                else:
                    os.close(fd)
                remove_windows_stage(temporary, stage_info)
                raise


def access_identity(_path, stream):
    if os.name == "nt":
        return WindowsFileSecurity().identity(msvcrt.get_osfhandle(stream.fileno()))
    info = os.fstat(stream.fileno())
    return info.st_uid, info.st_gid


def verify_writable_snapshot(path, snapshot, info, security):
    current, current_info, current_security = read_todo(path, for_write=True, with_access=True)
    verify_snapshot(snapshot, info, security, current, current_info, current_security)


def verify_snapshot(snapshot, info, security, current, current_info, current_security):
    if (current != snapshot or not os.path.samestat(info, current_info)
            or current_info.st_mode != info.st_mode or current_security != security):
        fail("conflict", "TODO changed before commit. Reconcile the current record first.")


def remove_windows_stage(temporary, stage_info):
    try:
        if stage_info is not None and same_file(temporary, stage_info):
            temporary.unlink(missing_ok=True)
    except FileNotFoundError:
        pass


def publish(path, lock, lock_info, snapshot, info, data):
    with open_todo(path, for_write=True) as (source, source_info):
        security = access_identity(path, source)
        expected_security = security if os.name == "nt" else (info.st_uid, info.st_gid)
        verify_snapshot(snapshot, info, expected_security, source.read(), source_info, security)
        if os.name == "nt":
            temporary = path.with_name(f".TODO.md.{uuid4().hex}.tmp")
            fd = WindowsFileSecurity().create_stage(temporary, source, security)
        else:
            fd, filename = tempfile.mkstemp(prefix=".TODO.md.", suffix=".tmp", dir=path.parent)
            temporary = Path(filename)
    published = False
    stage_info = None
    try:
        with os.fdopen(fd, "wb") as stream:
            if os.name == "nt":
                stage_info = os.fstat(stream.fileno())
                plain_file(stage_info)
            if access_identity(temporary, stream) != security:
                fail("unsupported", "Replacement cannot preserve the queue's owner and access metadata.")
            if stream.write(data) != len(data):
                raise OSError("Short temporary write.")
            stream.flush()
            os.chmod(temporary, stat.S_IMODE(info.st_mode))
            os.fsync(stream.fileno())
        local_root(path.parent)
        if not same_file(lock, lock_info):
            fail("unsafe_path", "The queue guard was replaced before commit.")
        verify_writable_snapshot(path, snapshot, info, security)
        if os.name == "nt":
            staged, staged_info, staged_security = read_todo(temporary, with_access=True)
            if (not os.path.samestat(stage_info, staged_info) or staged != data
                    or stat.S_IMODE(staged_info.st_mode) != stat.S_IMODE(info.st_mode)
                    or staged_security != security):
                fail("conflict", "Staged replacement changed before commit.")
        try:
            os.replace(temporary, path)
            published = True
            fsync_parent(path)
            actual, actual_info, actual_security = read_todo(path, with_access=True)
            if (actual != data or stat.S_IMODE(actual_info.st_mode) != stat.S_IMODE(info.st_mode)
                    or actual_security != security
                    or (os.name == "nt" and not os.path.samestat(stage_info, actual_info))):
                fail("effect_unconfirmed", "Replacement readback differed. Reconcile the exact local TODO.")
        except (OSError, TransitionError):
            fail("effect_unconfirmed", "Replacement outcome is unconfirmed. Read the exact TODO before any further write.")
    finally:
        if not published:
            if os.name != "nt":
                temporary.unlink(missing_ok=True)
            else:
                remove_windows_stage(temporary, stage_info)


def transition(root, expected, edit):
    if not re.fullmatch(r"[a-fA-F0-9]{64}", expected):
        fail("invalid_edit", "Supply the SHA-256 of the entire exact TODO.")
    root = local_root(root)
    path = root / "TODO.md"
    plain_file(path.lstat())
    lock = root / LOCK_NAME
    with queue_guard(lock) as lock_info:
        snapshot, info, _ = read_todo(path)
        if digest(snapshot) != expected.lower():
            fail("conflict", "TODO no longer matches the expected whole-file SHA-256.")
        data = modify(snapshot, edit)
        if data == snapshot:
            return {"status": "no_change", "sha256": digest(snapshot)}
        publish(path, lock, lock_info, snapshot, info, data)
    return {"status": "updated", "sha256": digest(data)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", type=Path, required=True)
    parser.add_argument("--expect-sha256", required=True)
    args = parser.parse_args()
    try:
        edit = json.load(sys.stdin.buffer)
    except (ValueError, UnicodeError):
        result = {"status": "invalid_edit", "detail": "Read a UTF-8 edit JSON object from stdin."}
    else:
        try:
            result = transition(args.project_root, args.expect_sha256, edit)
        except TransitionError as exc:
            result = {"status": exc.status, "detail": str(exc)}
        except OSError:
            result = {"status": "io_error", "detail": "Local operation failed. Verify exact state before another attempt."}
    print(json.dumps(result, ensure_ascii=True))
    return 0 if result["status"] in ("updated", "no_change") else 1


if __name__ == "__main__":
    raise SystemExit(main())
