# Managing chats and task chats

A project may have several authorized managing chats for distinct recorded
management scopes, and one manager may own several sprints or directions.
Record each manager's exact ID, scope, assigned tasks and integration authority
in the existing sole TODO/evidence. Do not create a per-manager queue or require
a Director, a new registry or a manager for every sprint. A scope may be a sprint,
a disjoint group of tasks within a sprint, standalone tasks or a named direction;
its authority and boundaries must be established, not invented. Each task and
conflicting write/integration scope has one responsible owner. Preserve existing
shared-file owners, serialize shared TODO/number reservations and integrations
through their authorized update path, and reconcile the current base before
writing; several managers do not authorize concurrent overwrites. Very small simple tasks are performed directly by the manager; any change in the behavior of the application, project, skill or process requires a dedicated persistent task chat, even for a one-line or allegedly easy change, and other substantive work also uses a task chat. Apply [one task, one persistent chat](#one-task-one-persistent-chat) to distinguish a new task from its supporting substeps. A sprint is a plan/group of tasks in the sole TODO, not a chat: the manager divides it into logical stages by outcome and dependencies, and every substantive task in a stage gets its own dedicated persistent chat, so no aggregate sprint or stage execution chat exists. There is no one-chat-per-sprint, no shared sprint chat and no hidden hub or TODO parser/controller; stage order, the documented concurrency exception and task-chat titles follow [task chats inside a sprint](#task-chats-inside-a-sprint). Preserve existing
running work, ownership and pauses; inspect the folder and known chats first.

The session host, persistent coordination chat model and external executor model
are separate. Start new standalone coordination, manager and task chats on the
configured internal ordinary-primary identity. TokenBand does not create external
coordination chats. Use an eligible external executor or reviewer for the bounded
assignment under [routing](routing.md), with its own invocation and controls.

This chat-model default does not disable budget-saving external execution:
external executor, API and file-adapter assignments still follow [routing](routing.md),
with their own model binding, consent, capability and independent gates. Resolve
the chat choice from trusted current human settings using existing fields; no new
required setting/schema or global/account default change is introduced. Apply the
default only to new chats; preserve existing exact IDs and frozen provider/model/
effort, including historical external chats and the current managing owner.

Explicitly select and confirm the intended chat identity through a supported
host route. A requested or inherited model identity alone, stateless text request,
empty metadata draft or proposed configuration does not establish an executing
task chat. If the selected identity cannot run on a permitted supported route,
report the concrete capability or authorization blocker under
[requested-chat outcome](#requested-chat-outcome); do not silently substitute an
external model or weaken actual controls.

Use the [assignment fields](../assets/assignment-template.md) once, binding the
actual task and managing-chat IDs. [Communication](communication.md) governs
internal/human language; independent task scopes may proceed with disjoint ownership.

Use the configured host driver and its real protocol: [Codex native
sessions](host-codex.md) or [Claude native sessions](host-claude.md). For Kimi Code,
read [skill discovery and the native boundary](host-kimi.md); there is no bundled
Kimi-native driver. Other native routes need an implemented, qualified driver.
A manager in one framework may invoke
another host's qualified driver; this does not make their APIs interchangeable.
Check persistence, tools, exact-session continuation, permissions and execution
lifetime separately. Runtime presence and requested model flags are insufficient.

Before creation, save a protected pending record keyed by host, canonical folder
and task. Bind the managing-chat ID as an attribute; a changed manager must
reconcile ownership rather than allocate another chat. Keep authoritative control
state under the actual context control mode in [qualification](qualification.md#actual-context-and-control-integrity); a folder copy is a readable
mirror, never authority. Bind the native ID after acknowledgement. Unknown
acknowledgement or a crash never triggers automatic recreation. Changing output
path or resuming the manager does not authorize duplicate work. Technical receipts
do not replace TODO task status or ownership.

When the manager creates a task chat, begin its first visible message with a
short task description in the human's language: the task's display number/title,
what must be done and the expected result, drawn from the existing TODO scope.
The task chat's first public reply must also state that description before any
technical readiness marker; a bare READY is insufficient. In a readiness-only
initializer this is descriptive text, not permission to use tools or start work.
Preserve the host's identity, exact-marker and persistence checks; include the
expected description and marker in the initializer's known public response.
If a supported host fixes an initializer that cannot carry this text, record
that precise limitation and put the description in the first permitted visible
message; do not claim first-message compliance. Do not recreate an existing chat
or rewrite its history to retrofit an introduction.

Confirm native identity and persistence before sending the substantive brief.
Record each accepted turn and its expected ID. Continue the exact same chat;
steering delivery is not a model response. Do not automatically fork, copy,
change providers or start a competing turn to recover an uncertain outcome.
Respect native permission requests and the actual parent boundary. Missing
approval capabilities remain blocked; no permissive answers are synthesized.

## One task, one persistent chat

One substantive task has one persistent task chat. Review, recheck, reassessment,
supporting analysis and fixes for that same task are substeps of the existing
task, not standalone tasks or additional task execution units. Perform supporting
assignments through agents within the originating task chat, using a genuinely
supported in-chat or stateless mechanism. A separate independent agent session
does not mean a separate persistent project/UI chat. Do not create separate
persistent chats or standalone tasks for these substeps. Return their reports,
decisions and findings to the originating task chat and bind them to the same
sole-TODO item and evidence; no second queue is created. A genuinely different
substantive task gets its own persistent chat.

Use [routing and review gates](routing.md#review-gates) for actual independence,
fresh reviewer briefs without the author conversation, roles and consent. Every
supporting assignment still passes [EVERY-send admission](lifecycle.md#allocate-and-reserve-before-dispatch)
in that same TODO item and preserves its applicable frozen execution/state
bindings, including WORKFLOW_HOME/--config where used, and actual host controls.

Do not assume every host supports the needed agent mechanism. Use only a
supported, authorized in-chat or stateless route; if unavailable, record the
concrete missing capability for the affected step in the same TODO/evidence.
Do not invent or skip mandatory review, create a separate persistent review chat
as a workaround, or introduce a new permission flow merely because a mechanism
is missing. The unmet gate blocks acceptance and its dependent actions; continue
other useful authorized work.

Continuations and corrections reuse the exact task chat. The sole recovery
exception is the permitted linked internal replacement of a known-stopped
external task chat under [lifecycle](lifecycle.md#continuing-a-stopped-external-task-chat),
for the same task without competing writes or replay of unknown work. Preserve
existing allocated, running and unknown-owner chats, operations, ownership and
pauses; do not delete or archive existing chats or retrofit their allocation.

## Task chats inside a sprint

A sprint is a plan of logical stages recorded in the sole TODO; the stage
structure itself creates no chat. Inside each stage the manager creates a
separate persistent task chat FOR EACH substantive task, and no aggregate
sprint or stage execution chat exists. The very small simple manager-direct
exception stays available, with its no-chat rationale recorded in the TODO.

Stages execute in order by default: a later stage starts only after the
previous stage is accepted-complete under the normal gates. Exception: the
manager may run several stages concurrently when the sprint has few stages
and each stage has few tasks, with the current rationale documented in the
TODO, independent accepted dependencies and disjoint ownership/write-sets.
This remains a judgment call, not an invented numeric threshold, and there is
no broad all-stages parallel exception. Inside one stage, tasks with
independent scopes and disjoint ownership/write-sets may run concurrently;
conflicting tasks are serialized under
[lifecycle](lifecycle.md#allocate-and-reserve-before-dispatch).

Each task title includes its sprint code and sprint/task number, for
example `🟡 8.13 / AUS — API` and `🟡 8.14 / AUS — Tests` for queued tasks.
Use the canonical formats under [managing titles and intake](#managing-titles-and-intake).
Keep the stage in the sole TODO and opening task description, not in the title;
stage execution order is unchanged. The manager title remains reserved for
authorized managing chats for their recorded scopes; a task title grants no managing role.

Task boundaries, supporting substeps, continuation and preservation of existing
chats follow [one task, one persistent chat](#one-task-one-persistent-chat).

## Project and folder binding

All necessary working folders for a project, including sprint, task and Git
worktree folders, belong to ONE existing project,
never separate projects. When the manager creates additional folders for a
sprint, a task or a git worktree, every new chat and folder stays bound to the
current project identity so the interface does not show several projects for
one piece of work. This rule creates no new project, queue, registry or
setting, and it changes no role, permission, task status or ownership.

Keep four things distinct: the original project identity (`projectId` on
supporting Codex hosts), the
canonical project root (the project's main folder), the new chat's `cwd`, and
the actual task or worktree directory where the work happens. A different
working directory never implies a different project, and neither a similar
folder name nor a lookalike Git remote identifies a project.

New working folders the manager creates — for a task, a sprint or a git
worktree — are proper descendants of the canonical project root: inside that
root, never beside it. Before use, resolve the intended path and confirm that
the resolved location is strictly under the canonical project root. A sibling
of the root, a lookalike path that merely shares the root's prefix, an absolute
path outside the root and any `../` escape are rejected, and a symlink whose
resolved target leaves the root counts as outside.

If a selected supported host or worktree operation requires a path outside the
root, do not create or use it silently: use the supported inside variant, or
record the concrete limitation in the existing TODO/evidence and stop only that
outside-folder operation; continue other authorized work.

This placement rule governs newly created project working folders only; it
migrates nothing. Existing folders, roots, live owners and unknown receipts
stay as they are, and protected host state or credential stores are not
project working folders and are never migrated.

Resolve the host's project identity only from a verified current binding — trusted thread
metadata/readback or a client-visible project reached through a supported
operation — and only through a mechanism the selected host actually supports.
An unverified or unknown binding stays omitted and is recorded as pending in
the existing TODO/evidence; never guess an ID from a name, a lookalike Git
remote or an unrelated Desktop UUID. Reuse an existing verified binding for the
same project; a title or folder match alone is insufficient. Correct a known
mapping/read rejection before creation; a generic creation failure or unknown
ACK never authorizes replay.

Include every necessary working folder, whether newly created or reused, in
the existing project's supported folder/root association; preserve its other
existing roots. A shared chat project ID alone does not bind additional folders.

The Codex host surfaces and their observed limits are in
[host-codex](host-codex.md#project-and-folder-binding-on-the-codex-host):
starting a thread with `projectId` and `cwd`, assigning an existing project ID
to an existing thread, and setting an existing project's roots. When the
selected mechanism cannot express explicit grouping, use the conservative
fallback: keep the canonical project root as the new chat's `cwd` and state the
actual task/worktree directory explicitly in the brief, the command `workdir`
and absolute paths, without writing into the main checkout by accident. The
fallback is a permitted operating variant, not an attested GUI outcome.

`cwd`, backend persistence and pins are not evidence of UI grouping or project
membership; GUI visibility and project grouping stay separate observations
confirmed with the human. This rule cannot be fully confirmed on every host:
record the concrete residual limit — unverified binding, unsupported route,
unavailable GUI check — in the existing TODO/evidence instead of silently
weakening the requirement or promising all platforms. Apply the existing
[reservation/ACK/unknown checks](lifecycle.md#allocate-and-reserve-before-dispatch)
before any binding-related creation or send; binding adds no duplicate queue.

## Requested-chat outcome

A request to create a managing or task chat is an end-to-end outcome, including
supported-route discovery and completion of setup already covered by that request
and standing grants. Do not stop at an empty template, successful text API call,
READY, setup plan or absence of a dedicated chat-creation tool. Use existing
[setup](setup.md#complete-selected-chat-setup) and the selected host guidance.
This adds no permission, capability or exception to independent/native gates.

Resolve the requested role, model/effort, folder and persistence from the human
and trusted current settings; ask only for genuinely missing material choices.
Check that the request is for an internal coordination chat before preparing creation.
An external execution role does not choose the chat model. Preserve the assigned scope's
current managing owner until an explicit verified handoff. Creation alone does
not transfer TODO ownership.

Inspect available native creation tools AND the documented supported server/host
route when shell or another authorized local channel is available. Follow the
actual host/version; an absent direct tool says nothing about an uninspected
server route. If local inspection itself is unavailable, name that exact missing
access and mark server capability unknown, not absent. Do not write a new driver,
start another daemon or infer unsupported protocols to avoid a real limitation.

Distinguish role settings, a stateless text connection, a registered native
provider and a qualified tool driver. Reuse known endpoint/model/credential
references; a text-only declaration neither supplies native readiness nor proves
native creation impossible. Complete supported task-scoped setup within existing
authority, including repair of an unsuitable task-local execution profile under
[setup](setup.md#selected-native-session-setup), and continue this SAME request without a redundant human start. For a
necessary ungranted change, first prepare its exact scope/settings and explain
why it is needed; ask only for that decision or missing datum, never key values.
Do not change global/default settings, active sessions or actual controls.

Before creation retain lifecycle's reservation and protected intent. Save ACK IDs
before later calls, finish the initializer and verify reconnect/persistence.
Report exact requested/observed identity, real completion and client visibility
separately. No serving-model or tool-qualification claim follows from metadata,
READY or GUI. A previous unknown creation/turn blocks duplicate sends.

A blocked result must identify the last actual check, the specific unmet
prerequisite or denial, what remains unknown, and the prepared smallest next
setup action. "No chat tool" or "only text API configured" alone is not that
result when the supported host path has not been inspected. A verified lack of
access/protocol/transport or an actual denial is a valid boundary: do not promise
success everywhere, cycle providers or weaken permissions to remove it.

## Existing-session configuration

All bundled native commands currently preflight the selected configuration's main_external role and mode before reading the sprint journal. Retain the sprint's reviewed selected profile/model/effort, driver/runtime, context, environment and resolved binding. Primary-only mode blocks these native commands, including status/reconcile. Use a protected execution configuration with --config from creation through management; stage future role choices in a separate reviewed configuration instead of changing the old session's selected profile.

This bundled-command constraint is not the ordinary chat-model default above and
does not establish that a distinct supported authorized host route is unavailable.
If no permitted route supports the selected internal chat identity, retain that
concrete blocker; the new default changes no driver capability or mode check.

Keeping the original configuration path is the conservative operating procedure. A copied file alone does not establish binding equivalence, especially for @config references; an alternate configuration route needs independently reviewed binding equivalence and current authorization. The worker freezes config bytes within an operation, while cross-operation checks compare the stored execution binding, not the whole previous file hash/path. It does not automatically snapshot, adopt or migrate configurations. Persistent equality retains the logical native command/reference and actual controls, excluding resolved program filenames/release paths, executable fingerprints, version metadata and PATH/PATHEXT. Between completed operations the same exact acknowledged chat may continue through a changed ordinary command route; each operation still freezes its current environment. This never permits UNKNOWN/live replay or a new owner.

Ordinary Codex schema-2 work continues its exact original chat with authorized sprint-send under the current selected execution binding, actual permissions, idle/history and unresolved-operation checks. It does not require historical qualification evidence or a synthetic bootstrap. Diagnostic journals retain their original owner and evidence and remain separate; do not promote a diagnostic chat or its qualification pins into ordinary sprint-send. For lost or changed execution configuration, use only an authorized independently reviewed restoration/equivalence route; otherwise retain the blocker. Do not erase the journal, replay an accepted or unknown operation, create a replacement chat or select a new default model as recovery. Current human/provider/mode restrictions govern every operation: old settings never override a new prohibition or grant access. No automatic multi-profile lifecycle migration is implemented.

## Client and headless operation

Record backend persistence and client visibility independently. For authorized
server CLI work, verify native read after reconnect and supported discovery;
continue with backend persistence confirmed and client visibility pending if no
client is available. Verify the exact ID and intended folder/project/host in the
client when it connects. Native metadata alone never confirms UI visibility.
The absence of a GUI does not require a duplicate chat or prevent headless work.

An owned foreground launcher must remain alive while its turn runs. A qualified
native supervisor/shared daemon may retain accepted work after the caller exits.
Advertise only the lifetime actually supported. Close your own connection and
clean up only owned processes; never stop a shared daemon or another assignment.

Creation and management stay within explicit human-authorized coordination.
This workflow gives no permission for unrelated chats, schedules, publication
or messages to other people. Use each client tool's actual creation/registration
requirements when choosing that route, and verify it honors the selected model.

## Shared-host creation and exact-chat delivery

When the selected host supports the actual shared route, use the existing native
transport and RPC from the installed skill as described in
[Codex shared-daemon operations](host-codex.md#existing-shared-daemon-route).
This method describes observed host operations and existing controls; it creates
no new worker, driver contract, script, queue, database or control framework.
Prefer available native client tools when they support the selected chat
identity and actual controls. Check the supported server route before asking the
human to relay text.

Keep the selected chat identity separate from the external MAIN executor's binding.
Provider/model/effort select the authorized binding on the same supported host;
they do not require another daemon. For executor routing, a scoped temporary
ordinary-primary grant covers only its assignment, without changing external roles,
defaults, consent or review independence under [routing](routing.md). A source-side failure concerns
that route/request, not general provider incapability. Creation/short text does
not qualify tools or attest the serving model/effort.

Apply [EVERY-send admission](lifecycle.md#allocate-and-reserve-before-dispatch)
before shared-route dispatch. Client close does not justify another chat/worker.
Disjoint preparation can proceed; dependent implementation needs accepted interfaces.

For a new authorized internal coordination chat, retain protected creation intent and save the native
acknowledged ID before naming or any later call. Complete the no-tools initializer,
verify persistence after reconnect, and confirm GUI visibility separately with
the human. For an existing exact chat, reconcile before delivering a newly
authorized message. After client close, `notLoaded` may require `thread/resume`
on that SAME ID followed by `turn/start` on the SAME connection. Preserve the
frozen provider/model/effort and apply current authorized task controls; do not
restore a legacy restricted initializer profile for substantive work. Native tools
still require their separate qualification and actual approval bridge.

Unknown acknowledgement remains unknown and must never be replayed. A later
explicit human command can authorize a new, separately identified follow-up to
the same chat after reconciliation; retain the original intent/outcome and do
not present the follow-up as a retry or resolution of that unknown request.
For an active turn, use supported steering with its expected turn ID. Deliberate
`turn/start` steering of an active chat is permitted only for the exact host's
supported, qualified semantics; availability in a schema is insufficient.

Minimal human command (any human language; English shown only as one neutral canonical example): “In this task's existing chat, add the method to the documentation candidate; do not repeat the old uncertain request.” Resolve
the exact native ID from trusted records; the natural-language command is not
a substitute for identity, ownership or authorization checks.

## Ordinary conversation titles

The first eligible ordinary conversation turn may be the current chat's first turn or a later turn in an existing ordinary conversation or other verified unmanaged conversation. It is the turn when trusted current context or applicable ownership, task and archive evidence first confirms the exact ID of the current chat and its unmanaged, unarchived disposition, a stable meaningful caption is available, and the actual host supports the already authorized own-title operation for that chat. Start the title check on that turn without waiting for a separate rename request. Use `💬` (U+1F4AC) as the neutral conversation prefix. A title alone or a missing binding is insufficient. An active or former manager, a managed task and an explicitly archived chat follow their existing display rules. If a prerequisite is missing or uncertain, leave the title untouched. When a title change is expected, report the concrete limitation without delaying the ordinary answer.

Read the exact current title and preserve its meaningful caption. Use one leading `💬` followed by a single space and the caption. Normalize any repeated leading copies of that prefix and their separators only. Keep any icon or text that is part of the caption. On verified, explicitly authorized removal from the archive, replace only the recorded archive prefix as provided below. If the caption cannot be verified, leave the title untouched. An already-correct title is a no-op once earlier effects are settled. A confirmed application or a no-op completes this one-time check for the ordinary title.

Use only the actual host's supported own-title operation for the current chat. The availability of a managed-task title tool does not establish this capability for an ordinary chat. Before issuing a change, check for an earlier unresolved title effect and retain the exact ID, old title and desired title in the existing chat or permitted evidence. Verify the available ACK and exact title readback for the same ID. Report the concrete limitation if the route is missing, unsupported or denied. Reconcile an uncertain effect before any further title write, without blind resend. This procedure is limited to the current chat and grants no access to historical or foreign chats. Ordinary answers remain direct. Title handling creates no task, task number, sprint, manager, work state or automation.

After independently authorized and verified [manager adoption](#managing-titles-and-intake) or [task intake](#task-chat-intake-and-titles), its existing title procedure replaces the neutral prefix with the canonical managed title for the same ID. Apply that procedure's existing ordering and preserve the meaningful caption as appropriate.

## Managing titles and intake

Before the first actual project workflow action, including a human-requested project task/discussion chat, run owner/title intake for the instruction's scope before applying any mechanical chat-create exception. Its completed outcome is confirmed manager identity/authority for that scope plus an actually applied canonical title; otherwise it remains truthfully incomplete with the concrete limitation or the one missing decision. Reuse the existing sole TODO/evidence and exact manager/scope/task bindings; do not create a second ownership registry. Resolve the project/folder, the scope, the current chat's role and known exact identities. Perform a bounded, project/cwd-scoped check of trusted current owner/adoption/handoff records and relevant project chats, including the selected host listing's actual filters and pagination limits; no whole-home hunt or exhaustive history is required. A missing owner record or manager title, unfiltered first pages, age, a different model or missing rollout does not establish that the scope is free. An uncalled rename proves neither a host capability failure nor absence of management.

- If trusted reconciliation establishes that the instruction's scope is free and the current chat is an eligible coordinating chat, adopt management of that scope in the same chat, record its exact owner ID and scope in the existing TODO/evidence, and self-rename as below before its first management assignment. This ordinary trusted free-scope first adoption is automatic and requires no manual preassignment or additional generic start question. Another manager for a confirmed disjoint scope neither blocks adoption nor forces succession. A known worker does not self-promote. Creating another manager for an occupied scope requires an authorized division or the existing scoped succession rules, not a duplicate owner.
- If a manager for the scope is confirmed, preserve that exact owner. If its title needs updating, that manager must self-rename its own exact ID on continuation; a different requesting chat uses the existing authorized handoff/delivery path, without renaming another owner's ID or claiming an unperformed update. Do not silently drop the title step merely because ownership is already known. An explicit project-wide managing appointment remains valid for its full scope until an authorized division or transfer; permission for several managers alone does not perform that division.
- If an owner candidate for possibly overlapping scope remains unresolved, preserve UNKNOWN and perform the available bounded project/cwd reconciliation before asking the user only the single missing decision. Distinguish a historical task-local “current managing chat” or task-owner mention from an explicit project-wide managing appointment. A task-local role alone is not a current project-manager claim. An explicit human appointment or other trusted ownership evidence still matters even without a dedicated TODO owner field; resolve its actual scope and status rather than discarding it for lacking a formal binding. Absence of evidence is not permission for takeover. Do not arbitrarily narrow an unknown owner to manufacture a free scope. Independently authorized work with established disjoint scope may continue; a genuine uncertainty blocks only the possibly conflicting assignment. A requested discussion chat may proceed under its own existing admission/creation rules without an invented manager binding. Its human-visible result must report actual creation/ID/visibility separately, unresolved manager status, the concrete found limitation or one missing decision, and that manager intake remains incomplete. A separately completed creation may retain its own result, but is not completion of manager appearance. A pending note only in TODO/evidence is insufficient: before ending the turn, perform the available narrow check or ask the genuinely missing ownership decision directly in the human's language. Do not add a generic “start?” confirmation to already authorized adoption/self-rename.

Keep three separate outcomes: confirmed manager identity/authority, title ACK/readback, and GUI visibility. A pending or unknown title/rename is an incomplete title operation, not a missing owner, and it does not revoke a confirmed owner; retain the existing identity/rename limitation and unknown/non-replay rules below. A real denial, missing capability or unresolved owner keeps first-use incomplete and must be reported as that blocker; successful independent chat creation does not mask it. Manager intake, continuation and independently authorized work never require a timer, periodic manager schedule, reusable hourly prompt or schedule-setup follow-up. Honor an explicit human no-manager exception only within its stated scope. Greetings, ordinary factual conversation and installation/discovery alone do not activate management. Stop remains immediate. This intake changes no model, permission or global setting and bypasses none of the existing succession, quiescence, reservation or current-control requirements.

On first activation for a trusted free management scope, the current eligible coordinating chat adopting the workflow becomes that scope's manager. Record that adoption, exact owner and scope in the project's sole existing TODO/evidence and keep using that same current chat. When a chat legitimately adopts active management, or on continuation recognizes that it is an active manager for its recorded scope (not a historical inactive chat), it MUST rename ITSELF through the host's supported exact-rename operation to the canonical manager title below, without waiting for a separate human rename request. A new manager does this after verified scope adoption or transfer and before its first management assignment; a standby or unconfirmed successor must not present itself as the active manager. For an existing manager starting a sprint, first record the sprint as active in the sole TODO, then update its own title before creating or assigning that sprint's first task. Refresh the title after verified completion, cancellation or other active-set changes; on continuation reconcile it with the current TODO. Keep the descriptive suffix in the human's language, replace the old leading role icon/prefix rather than stacking it, and treat an already-correct title as a no-op. Verify ACK/readback where available. Preserve identity, project/history and ownership. An existing manager retains its recorded scope unless an authorized division or explicit verified transfer changes that scope. A standalone greeting or ordinary conversation is not workflow activation, and skill installation or discovery alone executes nothing, does not take over a global/account first chat, and grants no new chat, model, default or permission merely for adoption. If native identity or rename is unavailable, keep it unknown/pending with the concrete supported-route finding and continue only independent authorized preparation; never claim a fake title, visibility or owner.

On a later working turn after a verified handoff, resolve the latest human management instruction and its exact scope before classifying the current chat as active or former. When the human explicitly appoints or confirms this exact chat as manager for a verified disjoint and available scope, record the exact chat, source authorization and active scope in the existing TODO or its linked evidence. In the same turn, before any assignment in that scope, self-rename and verify the exact title using the current active manager display. The verified transfer remains in effect for its recorded scope. An overlapping scope follows the existing authorized division or succession, and uncertain scope or ownership follows the reconciliation above. A title request, observation or relay alone grants no management authority.

### Project common manager chat

A project's common manager chat is a persistent internal manager for discussion and proposal intake, subordinate to an explicitly appointed principal. It is neither an ordinary conversation nor a task execution chat, sprint hub or automatic successor. Through [manager intake](#managing-titles-and-intake), record its trusted appointment, exact child and parent IDs, bounded intake scope and current state in the existing sole TODO/evidence. Creation or a title grants no authority. Preserve other managers' scopes and task/write/integration owners; chief selection alone transfers neither their work nor the parent binding.

The common chat may answer factual questions, discuss, clarify, deduplicate and record proposals. It must hand every proposed execution task to the project's confirmed chief/main manager through the permitted return path, reconciling an uncertain recipient first. It must not execute tasks, including tiny fixes, dispatch workers, create execution subtasks, launch recovery or approve/accept execution. Earlier delegated scope, manager-direct small-work exceptions, supporting assignments and routing through another manager cannot bypass this restriction. A generic delegation cannot expand this role; changing the restriction requires an explicit human decision.

Before launching each common-chat-origin task, the chief must ask the human and obtain explicit current approval of that exact proposal and scope. The originating request, standing/API consent, silence or a delivery/manager ACK is not that approval. A valid already-recorded explicit approval for the exact same proposal/scope may be reused without a redundant question; changed work remains pending until explicitly covered. Another manager cannot launch it to evade this gate. This specific approval boundary does not reopen already-authorized unrelated work of other managers or tasks.

Keep deduplicated proposals as ordinary prose in a proposal-only subsection of the existing sole TODO, with detailed evidence linked if useful, not a second execution queue or registry. Retain the source/request, originating child and current chief/parent IDs, handoff state, approval state (`pending`, `approved`, `declined` or `deferred`), and exact approval source/scope. Use an authorized writer through the existing guarded update path; the role grants no TODO-write permission. Without it, use the permitted return path for the main manager to record the proposal. Proposal, handoff ACK, manager observation, human approval, launch and acceptance are separate facts. Before approval, do not allocate executable work, reserve execution numbers or create execution task chats/workers from proposals. After approval, the responsible manager applies [normal task intake](#task-chat-intake-and-titles) and [allocation/EVERY-send rules](lifecycle.md#allocate-and-reserve-before-dispatch), preserving actual owners, dependencies and independent acceptance, and links the execution task to its proposal.

At verified first chief-manager adoption, offer this chat once without blocking independent authorized work; create it only after the human chooses. An explicit request to create this common chat already supplies that choice. Record pending, declined or deferred outcomes without repeating the offer each turn, on upgrade or chief change; a later explicit request/changed choice may reopen it. For an existing project with no verified binding or previous offer/choice, make the one offer on the next actual authorized management continuation after bounded reconciliation, not by a bulk sweep. Use existing serialized creation/intent checks and reuse the exact bound chat; uncertain creation/title/delivery effects require reconciliation, never duplicate creation or blind replay.

Use the existing [manager display/chief rules](#chief-manager-and-role-icons), with a meaningful caption such as `Чат`; a trusted chat-specific display exception remains local. Follow [succession](#manager-succession-and-handoff) for explicit parent/scope transfers, not takeover on silence. [Requested-chat outcome](#requested-chat-outcome) governs actual host creation, title/readback, grouping and visibility; workflow appointment or shared folders grant no colleague ACL or multi-user access. [Return/report rules](lifecycle.md#task-chat-cessation-report) govern handoff and actual manager intake: a saved file or ACK is not observation/acceptance or a wakeup guarantee. Existing wait, Stop, UNKNOWN and [no-automation rules](lifecycle.md#manager-state-check-without-automation) remain in force.

### Chief manager and role icons

Every project with active managers has exactly one chief manager. With no active managers, the role is vacant. With one active manager, that manager is chief. With several active managers, apply this order:

1. Honor a verified explicit human appointment of an active manager as chief for this project.
2. Otherwise, select the active manager with the earliest effective appointment in the existing sole TODO/evidence. Establish the order at verified adoption through the serialized shared update path. Use the order of those verified appointments, independent of chat creation time, sprint number or title. Keep the order through idle turns, work pauses and scope changes as long as the appointment continues.

Reconcile current bindings from the existing sole TODO/evidence before a new manager starts or on a verified change of chief. Record the resulting chief, exact chat ID and selection basis in ordinary prose in the existing management record through its authorized update path. For existing appointments, use their verified effective order. If evidence could change the selection, reconcile it before recording a new chief or taking the disputed action. Seek the one missing decision when the records cannot resolve it. Independent authorized work may continue.

Recompute on verified relinquishment or succession. Apply the existing handoff boundary before any conflicting action, including release or exclusion of the old owner's conflicting actions and callbacks. Chief selection does not transfer a manager's operational scope, task chat, source lease, Stop, outstanding wait or unknown operation. Preserve all existing authority and evidence in the affected scopes.

The chief coordinates project priorities and dependencies. The recorded owner of a shared file or integration boundary continues to decide how to sequence the work on it. If no owner is recorded and the eligible managers already authorized to make the shared change cannot agree, the chief records one responsible manager for that change in the existing TODO before the shared write. If the actual rights or existing owner remain uncertain, reconcile them before the disputed action. Each scope manager retains sole dispatch, recovery, review intake and acceptance for its assigned work. Chief selection authorizes neither interference in delegated work nor a separate approval stage for disjoint work.

| Current role | Leading role display |
|---|---|
| Sole verified active manager, or a verified active non-chief among several | Always `🧑‍💼`; any applicable single own-wait icon is second under the manager wait-status rule below |
| Verified chief manager among several verified active managers | Always `🧑‍💼`; any applicable single own-wait icon is second under the manager wait-status rule below |
| Former manager, including a former chief who has left management | `👤` |

Determine the active-manager count by verifying all current project management appointments across scopes, not from titles or task chats. A sole active manager remains chief under the selection logic above but has no `⭐` display marker; with several verified active managers, only the verified chief receives `⭐`, placed immediately before the uppercase literal `MANAGER` as `⭐ MANAGER`, never before the person or own-wait icon. If the count or any appointment needed for the display is unknown, reconcile it before selecting the display rather than fabricating a single-manager state. These markers change display only: they do not appoint a chief, change an owner or alter the existing role/chief selection logic. Once the underlying facts are verified, applying the selected display requires no additional human confirmation.

A former chief still managing an assigned scope uses its current active role. A manager whose final scope has ended uses `👤 MANAGER — <former scope description>` without an active sprint number or wait indicator. After verified replacement of the only manager, the successor uses `🧑‍💼 MANAGER — TokenBand на Windows` and the former manager uses `👤 MANAGER — Прежний менеджер TokenBand` as illustrative titles. Each affected chat reconciles its own exact chat title on authorized continuation or during its own handoff turn. For a known own manager title, replace a legacy `🧭` or `👑` prefix with the currently verified role display in that exact reconciliation, without stacking it. In that same exact own-title reconciliation, replace a legacy leading `🙋`, `💤` or `⏳` from the prior manager-title format with the currently verified role display; for a verified active manager, that is leading `🧑‍💼` plus the applicable single second own-wait icon derived only from verified current wait facts. The old glyph alone proves neither current active management nor a current wait; unresolved role or wait facts require reconciliation, not an inferred or stacked display. During that same exact own-title reconciliation, remove an old leading `⭐` before the role icon; if and only if the chat is the verified chief among several verified active managers, place one `⭐` immediately before `MANAGER`; otherwise use no `⭐`. Never stack role icons or chief markers. No bulk rename of historical chats or foreign-chat write is authorized.

For an active manager, put its current role display before `<sprint> / MANAGER — <sprint description>` for one active sprint: a sole active manager or non-chief uses, for example, `🧑‍💼 8 / MANAGER — Авторизация`, while the verified chief among several verified active managers uses `🧑‍💼 8 / ⭐ MANAGER — Описание`. With several active sprints use one title, for example `🧑‍💼 8,9 / MANAGER — Вход и оплата`: list all of this manager's current active sprint numbers in numeric ascending order, separated by commas, then a slash, the uppercase literal `MANAGER`, a dash and a common description. When the chief marker applies, place it immediately before that uppercase literal, forming `⭐ MANAGER`; never put it before the role display or numbers. Do not include sprint codes in a manager title. Draw active sprints and standalone tasks only from this manager's own recorded scope in the sole TODO, not another manager's scope or the historical plan. Include `0` exactly once in the same active-sprint display whenever that scope has at least one active standalone task: standalone-only work displays `🧑‍💼 0 / MANAGER — Текущая работа`, while standalone work mixed with sprints 2 and 8 displays `🧑‍💼 0,2,8 / MANAGER — Текущая работа`. Remove completed or cancelled sprints and completed or cancelled standalone tasks from the active set while retaining their records. Waiting or paused work is not completed and does not leave the active set merely because of that state. If the scope has neither an active sprint nor an active standalone task, use `<role display> MANAGER — <scope description>` without a number or slash, placing an applicable chief marker immediately before `MANAGER`, as in `🧑‍💼 ⭐ MANAGER — Описание`; never invent a number. Unknown active state requires reconciliation, not an invented empty set. Sort numerically rather than lexically, breaking numeric ties by ascending exact number text (for example `2,8,13`). A real legacy sprint labelled `00` remains visible as that exact string and is distinct from standalone `0`: with both and sprint 2 active, display `0,00,2`; never normalize or remove either entry. The standalone `0` is only an accounting/display marker: it creates no actual sprint, additional chat, chat group or registry and changes no positive sprint number or code. This display rule alone authorizes no historical, foreign or unknown-owner chat sweep. Reconcile the current own manager title and known owned task titles only through the existing authorized exact-ID title procedure.

**Wait status in manager titles.** An active manager always keeps leading `🧑‍💼`. For the manager's own actual blocking wait, place immediately after it the single own-wait icon selected by [engineering and acceptance](lifecycle.md#engineering-and-acceptance): `🙋` for a human, `💤` for another chat or delegated model, including root or a stateless delegated reviewer/worker, or `⏳` for another concrete non-human/non-chat wait, producing respectively `🧑‍💼 🙋`, `🧑‍💼 💤` or `🧑‍💼 ⏳`. If several own waits coexist, use that same precedence and still only one second icon. This second icon never replaces the leading person and is not an additional wait segment. With no own wait, add no second own-wait icon. A pending answer without blocking effect while the manager continues useful independent authorized work sets no own-wait icon. Keep an applicable chief marker immediately before `MANAGER`, not before the person or second own-wait icon: a sole active manager or non-chief uses, for example, `🧑‍💼 🙋 MANAGER — TokenBand на Windows` or `🧑‍💼 💤 MANAGER — TokenBand на Windows`, while the verified chief among several verified active managers uses `🧑‍💼 🙋 ⭐ MANAGER — TokenBand на Windows` or `🧑‍💼 💤 ⭐ MANAGER — TokenBand на Windows`; with active sprint 8, that chief's other-chat wait title is `🧑‍💼 💤 8 / ⭐ MANAGER — Описание`. For a subordinate-only human wait, keep the normal person display and use one replaceable segment immediately after the role display, with a space on each side when it is present. The rest of the canonical title follows the sprint and scope rules above; for example, a verified chief with one subordinate-only human wait uses `🧑‍💼 8.3 ↳🙋 8 / ⭐ MANAGER — Описание`. Any own-wait display takes precedence over and hides the subordinate segment without clearing or resolving its recorded reason. Subordinate other-chat/model or external-process waits create no additional manager-title segment or registry.

The manager has an own human wait when it has asked a blocking question in its own chat and still needs the human's answer. This includes a task question the manager itself asks the human in the manager chat. An own other-chat/model wait follows the same actual-wait and canonical-record rule, including root and stateless delegated reviewers/workers; no separate task/stage or persistent other chat is required. Record known exact other chat/task/turn or stateless assignment/invocation identifiers and the needed result or reason without inventing unknown identifiers. Identifier discovery, manager/root observation or read, and notice/transport ACK are not new prerequisites for admitting an own observed wait; exact-title ACK/readback and the existing guarded/pending-effect and non-replay procedures remain unchanged. Receiving a task WAIT notice by itself leaves the manager's own wait unset. A subordinate human wait is an open blocking human question asked in a task chat in the manager's recorded scope and verified through the [existing WAIT intake](lifecycle.md#task-chat-cessation-report).

In every row, place an applicable chief `⭐` immediately before `MANAGER`.

| Manager's own wait facts | An owned task chat has a subordinate human wait | Role and wait display |
|---|---|---|
| Any human wait | No or yes | Use `🧑‍💼 🙋`; hide the subordinate segment without clearing its recorded reason |
| No human wait; any other-chat/model wait | No or yes | Use `🧑‍💼 💤`; hide the subordinate segment without clearing its recorded reason |
| Neither of those; another concrete own wait | No or yes | Use `🧑‍💼 ⏳`; hide the subordinate segment without clearing its recorded reason |
| No own wait | Yes | Keep `🧑‍💼` with no second own-wait icon, then `<task number(s)> ↳🙋` |
| No own wait | No | Keep `🧑‍💼` alone and omit the wait segment |

For a subordinate-only wait, read the exact canonical `sprint.task` number from the existing TODO mapping for each verified open subordinate wait. List each verified task once in ascending numeric order by sprint and then by task. Break numeric ties by the exact number text and preserve each canonical number's exact spelling, including a legacy `00` sprint prefix. Join the numbers with commas without spaces, then append one space and a single `↳🙋`. A standalone task contributes its full canonical `0.<task>` accounting number exactly once in the wait status; never shorten it to `<task>`, repeat its `0`, or put the task number in the active-sprint block. The active-sprint block independently follows the rules above, so active standalone work contributes exactly one display `0` there.

- One waiting task in sprint 53 displays as `🧑‍💼 53.12 ↳🙋 53 / MANAGER — Авторизация`.
- Waiting tasks in two sprints display as `🧑‍💼 8.3,53.2,53.12 ↳🙋 8,53 / MANAGER — Авторизация`.
- A standalone wait displays as `🧑‍💼 0.7 ↳🙋 0 / MANAGER — TokenBand на Windows`.
- A standalone and a legacy sprint task can both wait, as in `🧑‍💼 0.7,00.7 ↳🙋 0,00 / MANAGER — Авторизация`.

Record the exact chat ID and outstanding question or decision as ordinary prose in the existing TODO entry for the relevant task or management scope before updating the manager title. If an applicable task number is unresolved, reconcile the mapping before changing the subordinate status. Keep the verified wait in TODO and record the pending title update without inventing a number.

In the same turn when a wait is confirmed as opened or resolved or the verified list changes, and on continuation, the manager recomputes the wait status and reconciles its own exact title. It must replace the whole wait segment when the list changes even if `↳🙋` remains. Reconcile any uncertain evidence that could affect the selected status. If the title exceeds a host limit, apply the existing description-shortening rule below, keep the verified number list intact, and record the concrete host limitation if the title still cannot be applied. The checks for updating the title below apply to this status.

Each authorized manager uses a manager title for its own recorded scope. Several managers may coexist; this does not require an extra manager for every sprint or task. One manager may handle several sprints, and different managers may handle explicitly disjoint task groups within one sprint. Use the description to distinguish their scopes. Rename only its own known exact ID through the supported operation. A title grants no role or permission. If the full title exceeds a host limit, shorten the common description while preserving all active sprint numbers; if it still cannot be applied, record the concrete host limitation and do not claim an unapplied title. Unknown rename outcome requires reconciliation, never recreation or blind resend. Apply lifecycle's [reservation/ACK/unknown checks](lifecycle.md#allocate-and-reserve-before-dispatch).

At creation/adoption or continuation of an active manager that controls project
tasks, do not create or require a timer or arrange a periodic manager schedule.
[Manager state-check without automation](lifecycle.md#manager-state-check-without-automation)
governs actual working turns, callbacks and handoff; an inactive chat receives no
schedule, automatic takeover or separate task queue.

### Task chat intake and titles

For the explicit-handoff intake path, a chat the human opens independently
stays outside the managed task queue until
the human explicitly hands it to the responsible manager as a task. A verified
human instruction in the responsible manager's chat to take that exact
existing chat as a task is such a handoff and requires no new command in the
target chat. Separately, a verified direct human command in an eligible
unbound existing project chat to change durable project rules or
project/external data also triggers this canonical task intake without an
explicit handoff. Each path is independently sufficient to trigger intake;
complete intake before the first new dependent mutation. Ordinary factual questions and
ordinary authorized meaning-preserving own-title corrections remain ordinary.
Verify the canonical project, the exact chat ID and the recorded manager's
scope. Reconcile existing task bindings and any unresolved ownership or live
effects before taking over. An intake trigger alone appoints no manager and grants no
TODO write, external permission, cross-chat messaging or manager role. Before
that dependent mutation, establish two separately verified persisted facts
through an authorized writer, with exact canonical readback: (1) the unique
owning entry in the existing sole TODO and (2) the exact working task-chat ID
bound to that entry or, only under the genuine existing very-small-simple
manager-direct exception, the exact acting manager bound to that entry with its
required no-chat rationale recorded. Reuse the existing matching entry, or
reserve one task under the normal allocation rules only if needed; an already
exact binding needs no duplicate. For work requiring a task chat, bind that
entry to the same existing chat ID and preserve its history: the
independently opened chat becomes the same persistent task chat, not a
replacement chat. Any change in the behavior of the application, project, skill
or process still requires a dedicated persistent task chat, even for a one-line
or allegedly easy change; neither small size nor an existing manager role
weakens that rule. A proposal, local note or API/helper receipt alone cannot
establish either fact. In a report-only chat, use the recorded scope manager
through the already permitted report/return path; the manager persists the
entry and binding and returns exact authorized readback, with no implied TODO
or messaging grant. If the required persisted facts or readback are unavailable,
give the precise blocker before the dependent mutation, block only work
depending on that unavailable intake and continue independent authorized work;
create no second local or global queue. Record the state supported by current
evidence. Actual work-start evidence is required independently of intake or
handoff. Historical reconciliation only links supported evidence to canonical
accounting under existing authority; it never replays prior writes or
fabricates a work start.

After binding the chat, the manager sets its first canonical task title using
the recorded task number, description and verified state. This first managed
title can replace the full prior title whether or not it has a recognized
state icon. The leading-icon and suffix-preservation requirements below apply
to later status updates. Use the exact-ID, ordering, ACK and readback checks
for both. In guarded collaboration, reserve the first title in the same
guarded TODO transition as the binding. A new guarded start or resume still
uses the [task-owned work-start rule](lifecycle.md#task-owned-work-start) for
its own `⚙️` title change and honors any pending first-title effect.

A newly created task chat uses `🟡` for its queued or reserved start. Title each sprint task chat `<state icon> <sprint>.<task> / <CODE> — <task description>`, for example `🟡 8.13 / AUS — Восстановление пароля`. Put the dot-separated number first, then a slash, the sprint code (at most five characters, uppercase), a dash and the description in the human's language. Do not append a role word to the code. Outside any sprint, title the standalone chat `<state icon> 0.<task> / <task description>`, for example `🟡 0.13 / Обновить справку API`. Keep the full `0.<task>` before the slash; after the slash comes only the description, with no sprint code, `NULL`, `TASK`, placeholder or extra dash. Retain the existing `0.<task>` accounting number and its mapping in the sole TODO and receipts; the title displays that same number and does not renumber the task. Keep the sprint stage in the sole TODO and opening task description, not in the title; stage execution order remains unchanged. Manager and task-coordinator roles remain unchanged.

Sprint numbers are positive integers in one namespace across the whole project, not per manager, chat or stage. Honor an explicitly human-selected unused number; otherwise allocate one above the highest ever allocated sprint number (start at 1). Gaps are allowed; numbers do not determine execution order or override dependencies. Task numbers are positive integers within each sprint, continuing across its stages; allocate one above that sprint's highest ever allocated task number (start at 1). Outside any sprint, retain `0.<task>` as the accounting number in the sole TODO and receipts and display that same full number in the chat title, for example `🟡 0.13 / Update API reference`. The accounting `0` means outside a sprint and creates no actual sprint, additional chat, chat group or registry; these tasks have their own project-wide task sequence starting at 1. A genuine one-task sprint keeps a positive sprint number, for example `9.1`.

Each sprint also has one meaningful uppercase code of at most five characters: a word or abbreviation for the sprint goal in the human's language, not a random generator. Assign it in the existing TODO when the sprint is planned, before the first chat for that sprint is created. Check codes already used by this project in the existing TODO/evidence, including case-insensitive collisions, and take an unused code without the title delimiters comma, dot or slash; do not create a new registry or canonical ID. Preserve an explicitly human-selected code unless it conflicts with an existing code. Outside-sprint work has no sprint code. If a legacy sprint has no code, assign one once before its first new chat; do not bulk-rename old history. After use, the code is stable; changing it requires an explicit decision, agreed old-to-new mapping and a known owned rename. When an explicitly authorized format change shortens an existing longer code, choose a unique code within the five-character limit and record the mapping before using it; do not blindly truncate into collisions or rewrite historical records.

Before creating a task chat, the manager responsible for that task reserves its number and mapping to the existing task ID in the sole TODO through the established serialized shared-write path; after ACK, attach the exact returned chat ID to that same reservation. Allocation stays project-wide, not per manager or scope; reconcile shared reservations before assigning, without racing independent read-max/write-new updates. Reconcile current and retained historical allocations before assigning a number; unknown or conflicting allocations block only the affected allocation. Preserve existing numbers, task/native IDs and history. Never reuse cancelled or archived numbers or reset sequences on stage changes or manager handoff. If a legacy project already uses real sprint 0, obtain an explicit human relabeling decision before reserving `0` for standalone tasks. A human-selected legacy label such as `00` is distinct from `0`: preserve it as an exact string in the TODO, titles and comparisons, never normalize it to integer zero. For example, `00.1` is task 1 of that legacy sprint and remains visible in its title; standalone accounting number `0.1` is shown in full as `0.1` in its chat title. Record the old-to-new display mapping while preserving original task/sprint IDs and receipts. Resolve other incompatible legacy numbering explicitly; do not silently renumber it. No second registry, mass migration of historical/foreign/unknown-owner chats or duplicate task is authorized.

**Task-plan retirement versus chat archive.** A decision not to perform a managed task belongs outside the active execution plan: record the authorized cancellation or verified unnecessary outcome and its reason in the existing TODO, without marking it accepted-complete. Temporary deferral remains a pause or queue entry, and completed work retains its accepted result. Preserve the record rather than treating it as performed or erasing it. These task dispositions do not by themselves authorize a host chat archive action or its display marker; explicit chat archival remains separate below.

**Archived chat titles.** For an explicitly recorded archival disposition, use `❎` (U+274E, cross mark button) for a managed task chat and `☑️` (U+2611 U+FE0F) for ordinary and manager chats. The platform determines color and rendering. The sole TODO keeps archival disposition, task execution state and the reason and actual result of any terminal closure separate. Verify the host archive action and any accepted result through their own evidence. Require an explicit Archive-menu action or an unambiguous direct human instruction identifying the chat or scope. Finishing or closing work, Stop, silence, age, an executor DONE or an accepted result alone is not archive authority. Record the decision in the existing task/scope TODO or linked evidence before its title effect; an ordinary discussion without a managed task does not acquire a task, number or team merely to record its archive decision. A historical title or an existing `❎`, `☑️` or legacy `📚` requires separate evidence of the decision and any host archive action.

For an archived managed task chat, use leading `❎` in place of its prior leading icon. Preserve any existing number, code and meaningful description. For example, `✅ 9 / Настройка` becomes `❎ 9 / Настройка`. For an archived ordinary chat, use leading `☑️` in place of its ordinary-conversation prefix and preserve its meaningful description. For an archived manager chat, retain the currently selected role display: a verified active manager uses leading `🧑‍💼`, then at most one applicable own-wait icon (`🙋`, `💤` or `⏳`); a former manager uses `👤` without a wait icon. Place the explicitly authorized archive overlay `☑️` immediately after that complete display, so any own-wait icon remains second; preserve any applicable chief `⭐` immediately before `MANAGER` and the currently selected wait, sprint and description fields. Examples are `🧑‍💼 ☑️ 8 / ⭐ MANAGER — Описание` and, when that verified chief's own chat has a human wait and its scope has no active sprint or standalone task, `🧑‍💼 🙋 ☑️ ⭐ MANAGER — Описание`. This is only the existing role display, at most one own-wait icon and the existing archive overlay, not an additional multi-status stack. A subordinate-only wait retains its exact task-number segment after `☑️`, while an own wait still hides that segment without clearing its reason. Archival display takes precedence over the task-state display while the chat remains archived, including accepted-success and a recorded work start; keep the actual task state and any accepted result in the existing TODO. An archived accepted-success task displays `❎`. Archiving changes no manager/chief appointment, scope, ownership, Stop, acceptance, pending question or UNKNOWN operation and proves no termination or cleanup.

Use the same exact-ID reservation, ACK/readback and unknown/non-replay procedure below for the title. Keep the recorded archival disposition, confirmed title and actual host archive action separate; report an unsupported or unconfirmed host action as such. This title rule performs no host archive/unarchive operation. On explicitly authorized removal from the archive, reconcile the current TODO and restore its corresponding task/manager title from the verified actual state: an archived accepted-success task returns to `✅` from that existing verified acceptance, a task in terminal closure without success uses `❎` from that existing verified closure, and other states use their canonical icons. The shared `❎` glyph does not itself establish terminal state or archival disposition and does not merge those separate TODO facts. Do not automatically restore an old `⚙️`, declare a start, invent new acceptance or accept a result. After verified authorized removal from the archive, an existing verified unmanaged ordinary chat restores its [ordinary conversation title](#ordinary-conversation-titles) through supported own-title handling, replacing the confirmed archive prefix and preserving its meaningful description.

For an authorized title update, the exact task chat renames only itself through the host's supported own-title operation; a permitted manager fallback renames only the exact known owned task chat through its supported exact-ID operation. Verify ACK/readback where available. An already-correct title is a no-op; replace the old leading role icon/prefix rather than stacking it. Preserve the meaningful task/outcome suffix. Apply lifecycle's reservation/ACK/unknown checks: an unknown outcome requires reconciliation, never recreation or blind resend. Renaming alone changes no sprint membership, role, permission, task status, ownership, dependencies or work state.

#### Task-chat state-icon application

For task-title changes under [engineering and acceptance](lifecycle.md#engineering-and-acceptance), the exact bound managed task chat uses this rule; `⚙️` additionally follows [task-owned work start](lifecycle.md#task-owned-work-start). For an actual transition to any current task state—queued `🟡`, working `⚙️`, human wait `🙋`, dependency wait `💤`, pause `⏸️`, accepted-success `✅` or terminal closure without success `❎`—the default title writer is that chat itself. In an active authorized turn, after the canonical state and its required evidence or reason are recorded in the owning TODO, it applies its own leading icon under the lifecycle rules and guarded title order below. On authorized reopening, use the same exact chat ID and preserve the canonical number, code and meaningful suffix, including exact `0` and `00` spellings; no project-wide sweep is authorized. An ordinary unmanaged chat acquires no task, number or state icon from this rule. Manager self-renaming, including its own human-wait segment and scope recomputation, remains unchanged.

At initial working admission and each newly authorized phase after initialization, the manager explicitly binds the task's own-state recording and own-title scope, or its permitted report-only return path, in the existing entry and assignment. Distinguish initializer-only restrictions from lasting narrower grants; do not silently expand either. A direct human start or resumption in an existing task chat uses this same admission, not a new chat or repeated human start permission for already covered work. Report actual work or waits through the permitted path in that working turn; manager intake records the current facts instead of leaving the completed initializer's creation status as current while final integration is pending.

Self-application changes only display. It does not let the chat invent a state or make queue, dependency, pause, cancellation, unnecessary-closure or acceptance decisions, and grants no permission; the manager retains those decisions and integration. Only within an explicitly admitted task-local shared-TODO write scope may the chat use the existing guard to record verified own observed work, cessation or wait facts, bound to its exact task row, chat and attempt; it may not write the whole queue. This never expands a narrower live or frozen assignment, including read-only/source-only or TODO-forbidden scopes, and neither configuration nor the helper creates authority. Without that grant, use the existing permitted report path so the manager records the canonical state and any required title reservation. On a permitted return carrying that exact reservation, the chat may perform only its own host rename and return the actual ACK/readback evidence through the existing path; an already authorized TODO writer settles the reservation. Without such a return, retain the concrete pending display effect in the permitted report/evidence path, make no applied-title claim and do not manufacture a new global permission question.

For `✅` (U+2705), require actual manager acceptance following the required independent review, recorded as accepted-complete in the canonical TODO, with verified delivery/read evidence bound to the exact task/chat and acceptance record. Author DONE, a report, transport ACK or archiving alone is insufficient. Use `❎` (U+274E) for terminal closure without success only after an explicit authorized final cancellation, unnecessary closure or definitive terminal stop/closure and its reason and actual result are recorded separately in the canonical TODO. A temporary Stop, pause, deferral, block, wait or UNKNOWN is not final closure and receives no terminal `❎`. Stop is obeyed immediately and is never delayed for that record, title, report or notice work. DONE awaiting review or acceptance uses `💤` when the actual outstanding reviewer, root/manager or other chat/model response, result or action is blocking and recorded under [engineering and acceptance](lifecycle.md#engineering-and-acceptance); no separate review task or stage is required. An author DONE or transport ACK does not clear that substantive wait or establish acceptance. For an external blocker, apply the external follow-up rule in [engineering and acceptance](lifecycle.md#engineering-and-acceptance). For the chat's own reported blocking human question, an admitted canonical record of the observed human-wait fact permits local `🙋` without manager observation or notice ACK; the manager still controls its authoritative disposition. No new ACK loop or universal manager confirmation is added for an observed transition already covered here. Deliberate pause, idle and unknown remain distinct, and confirmed cessation evidence is still required. The cessation report and any notification remain separate from the title effect. Stop is immediate and is never delayed for TODO, title, report or notice work.

Use the host's actually supported operation for the chat's own exact ID; do not infer a general `set_thread_title` capability for a plain chat or any host. An unavailable, unsupported or denied current route leaves a concrete pending effect and permits only a permitted fallback below, not denial bypass, a forced worker or schedule wakeup, or a promise that a stopped chat will self-apply. The owning manager is not a competing routine second writer. Its fallback is limited to that exact known owned task when the chat cannot safely self-apply, has no executing turn or lacks real self-title capability, or when a known-unissued or terminal-no-effect outcome needs reconciliation; it uses current canonical state and the same guarded order. Apply `❎` as the separate task archive display only under [archived chat titles](#task-chat-intake-and-titles) and its explicit archive authority; using the same glyph for terminal closure without success does not itself invoke that archive authority or merge the two TODO facts. No archive icon grants a host action or proves task acceptance.

For a status-icon-only update, preserve every character after the leading icon, including the displayed task number, any sprint code, and the description. A separately authorized title-format reconciliation may restore the full displayed number from the verified existing accounting mapping, such as `1` to `0.1`; derive the leading icon from the latest verified canonical TODO state even if the displayed icon is stale. Preserve the code where applicable, description, IDs and accounting number, and use the same exact-ID pending-effect, ACK/readback and non-replay checks. Verify the exact task chat ID against the sole TODO. Read the exact title first and treat an already-correct title as a no-op once earlier effects are settled. Require a recognized leading state icon before attempting a change. For the separately authorized formatting removal of a verified obsolete project prefix, read and match the exact full old title of the owned chat and ignore only that exact prefix before the state icon. This exception is limited to that format reconciliation. Recognized canonical leading task-state icons are `🟡`, `⚙️`, `✅`, `🙋`, `💤`, `⏸️` and `❎`. Recognize `❎` also as an archive display preimage for an authorized exact managed task title reconciliation or authorized unarchive; its terminal-state and archive meanings come only from their separate verified TODO facts. When reconciling an exact owned archived task with a leading `☑️` or `📚`, classify that prefix as legacy archive display only from independently verified archival disposition. Recognize legacy task `☑️` (U+2611 U+FE0F) only for exact verified reconciliation of that owned managed task. Recognize legacy leading `⏳` (U+23F3), `✔️` (U+2714 U+FE0F), `✓` (U+2713), `📚` (U+1F4DA), `❌` (U+274C) and `🚫` (U+1F6AB) only during an authorized transition or reconciliation for that exact owned chat. Never treat any current or legacy glyph alone as evidence of state, acceptance, cancellation, archive or host action. Do not sweep or bulk-update old titles.

Before the task chat or a permitted manager fallback issues the call for an existing task chat, an authorized TODO writer uses the [same guarded TODO order](lifecycle.md#task-owned-work-start) during a guarded collaboration, with every writer to that physical TODO coordinated under its admitted guard. Using the current base CAS, recheck the current verified state and the absence of an earlier unresolved title effect, then record the pending title reservation for the exact task row, task, chat, attempt and full desired title in ordinary TODO prose or linked existing evidence under that order. Release the guard before model, chat, network or RPC work. Where the actual Codex Desktop host contract supports it, the task chat uses `set_thread_title` without `threadId` to target itself; otherwise it uses the actual host's supported own-title operation. A permitted manager fallback uses the supported exact-ID route for the owned task chat. For either route, verify the ACK and exact title readback for the same ID wherever supported, then settle the reservation under the same guard. For a self-applying chat without a TODO write grant, the manager supplies the exact reservation and performs settlement from the chat's existing-path ACK/readback evidence; the chat writes no TODO. If the state changes in flight, retain the actual TODO state, settle the earlier call and reconcile against the current state. A delayed old manager call never rewrites that state or establishes the latest title; once its effect is settled, any further rename uses a new reservation for the latest canonical state.

An unresolved effect stops the task chat and any permitted manager fallback from issuing a competing title write. Clear it under the same order only with evidence that the earlier write applied or can no longer apply. Reading the old title alone cannot settle an in-flight call. The title API has no conditional write. Preserve a failed or uncertain effect for reconciliation and keep the verified TODO state. Respect Stop immediately. Never recreate the chat or blindly retry a rename with an uncertain effect.

For ordinary Codex schema2 use [ordinary execution](qualification.md#ordinary-codex-schema2-execution):
no historical qualification/bootstrap before create/send, no adoption of diagnostic
journals and no resume with an unresolved intent. Other host contracts remain.

Native persistence is not tool-free transport. Behavioral no-tools instruction,
observed absence of tool items on a checked turn, actual catalog suppression and
a qualified tools route are separate claims. Read-only can allow reads and deny
writes; it does not disable tools. Keep initializer observations within their
scope; reconcile unexpected use under [operations](operations.md).

## Manager succession and handoff

First adoption does not allocate a backup chat. On an explicit authorized succession,
use an eligible existing internal chat or complete [internal chat setup](setup.md#complete-selected-chat-setup)
for one separately bound successor; keep the original project, sole TODO and
evidence. An existing historical reserve retains its ID, binding and receipts.
Its inactive title establishes no ownership; preserve unknown earlier operations
and do not recreate it. Before the successor adopts, preserve protected intent,
exact ACK and persistence for any new internal chat.

Taking over an occupied scope requires an explicit authorized, verified handoff
of that scope's management, recorded in the existing TODO/evidence with the exact
old and new managing-chat IDs and transferred scope. A human-authorized division
must likewise establish each resulting scope and owner before conflicting action.
Before the new manager acts, reconcile that scope's current TODO ownership,
dependencies, pauses/Stop and unfinished or unknown operations and receipts.
Establish that the old manager can no longer issue conflicting management writes
or dispatches for the transferred scope under [operations' quiescence or
enforceable exclusion boundary](operations.md); silence, a stopped model or a
handoff note alone is insufficient. Preserve task write-owners and their
operations; management handoff does not transfer unknown task write ownership
or authorize replay. The old manager retains its other scopes; only the named
scope transfers, including on any later handback. After verified transfer the
new manager self-renames and the old manager reconciles its remaining scope/title
on continuation; titles alone never establish or transfer ownership.

Before a successor acts for the transferred scope, reconcile the former manager's
future and queued/accepted callbacks for that scope and establish quiescence or
enforceable exclusion under [manager state-check without automation](lifecycle.md#manager-state-check-without-automation).
Preserve old owners and unknown operations; an old callback is neither new authority
nor permission to restore automation. Do not inherit or retarget old callbacks.
A manager retaining other scopes may continue only their actual authorized work
after excluding the transferred scope and reconciling conflicting callbacks.
Changing these instructions alone disables or deletes no existing timer; any
exact-timer action is separate under that section and leaves the user's other
automations untouched.
