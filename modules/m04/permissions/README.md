# Permissions and access

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare Unix permissions and Windows access concepts

## Prerequisites

[Stopping disposable processes](../stop-process/README.md)

## Concepts

POSIX modes describe owner, group and other read/write/execute bits; directory execute means traversal. umask limits initial permissions, not existing modes. Windows attributes such as ReadOnly are separate from ACL entries and effective access; an ACL lists rules, while the actual token and inheritance influence access. Neither a mode nor an attribute alone proves a denial.

## Examples

Preparation for every live activity: follow the [safe workspace](../../m00/safe-workspace/README.md) and [disposable environment](../../m03/environment/README.md) lessons in a new empty, verified regular directory and a dedicated non-elevated training account/session containing no real secrets. Verify the absolute location and each path component, use only trusted system executables resolved to verified absolute locations, and stop if a command fails unexpectedly. Do not reuse a previous lab or load personal profiles. If these conditions are not available, use only the fictional activity. These are instructional examples, not tested M04 evidence. Separate representative fixed cases for Linux Bash, macOS Bash/Zsh, Windows CMD and PowerShell 5.1/7 were verified in Sprint 06 CI (106 of 108 slots native; the two PowerShell 5.1 job slots remain illustrative only), as recorded in the [M04 specification](../../../docs/specs/processes-permissions/README.md); Git Bash, WSL, emulators and interactive job control are not certified.

Create one absent fictional note.txt using the editor in the verified new workspace. Verify it is regular, single-link, owned by the training account, all parents are ordinary directories, no symlink/junction/reparse point, and record private initial metadata and bytes. If identity, link count or path confinement cannot be verified, do not mutate; use the fictional example.

Linux Bash uses `stat -c '%a %h %d %i' note.txt`; macOS Bash/Zsh uses `stat -f '%Lp %l %d %i' note.txt`; both may use `ls -ld note.txt`. Fields are mode, link count, device, inode in that order. Confirm exact mode 600, link count 1 and same device/inode on every check; if initial mode differs, do not change it for this exercise. Only with these conditions, `chmod u-w note.txt`, inspect expected 400, verify bytes unchanged, then `chmod u+w note.txt` and verify original 600 and identity. If any mismatch or replacement occurs, stop; do not blindly restore another file.

CMD: `attrib note.txt` and `icacls note.txt` are read-only inspection (icacls with no modification options). PowerShell 5.1/7: `Get-Item -LiteralPath 'note.txt' -Force` and `Get-Acl -LiteralPath 'note.txt'` for the same fixture, read-only ACL. `fsutil hardlink list note.txt` can assist link-count inspection only if available without elevation; a single listed name alone does not prove parent confinement or stable identity. A blank LinkType is insufficient. Windows reversible attribute demonstration, only with independently verified regular single-link identity, ordinary initial ReadOnly=false and unchanged ACL: `attrib +r note.txt`, verify ReadOnly=true and same identity, then `attrib -r note.txt` and verify ReadOnly=false and unchanged bytes/ACL. Same attribute tool may be invoked from either PowerShell using verified system path. If the checks cannot be satisfied, perform no mutation. Restore only while identity is still proven; never elevate or change ACL to rescue cleanup.

Fictional POSIX trace: same inode, link count 1, 600 to 400 to 600. Fictional Windows trace: same file, ReadOnly false to true to false, ACL unchanged.

## Expected results

Expected POSIX modes 600, 400, 600; the owner's write bit alone changes. Expected Windows attribute false, true, false; ACL remains unchanged. These are metadata observations, not a guarantee that a write will be denied. The fixture bytes and original metadata must be restored.

## Common errors

Do not equate chmod with icacls or attribute with ACL; do not infer effective denial from an administrator, root, or owner bit alone. Do not change umask expecting existing files to change. A successful metadata command does not prove the target was correct.

## Safety

No recursive permission changes, ownership changes, ACL edits, elevation or system files. Reject hard links, reparse points and uncertain identity before mutation; prefer handle/descriptor-bound operations when available. Manual checks are not atomic against hostile concurrent swaps. If any guard fails, leave the verified disposable lab alone and use fictional records; no wildcard cleanup or blind restore. Keep actual ACL contents and identity private.

## Guided activity

Explain the three octal digits in 600 and 400 and why a Windows ReadOnly transition is not equivalent. Compare fictional trace with an unsafe trace where link count becomes 2; identify the stop condition. If all live preconditions hold, verify reversible metadata and record only restored=true.

## Summary

Inspect and restore only verified disposable metadata; permissions, attributes, ACLs and effective access are distinct.

## Navigation

[Guide](../../../README.md) · [Previous: Stopping disposable processes](../stop-process/README.md) · [Next: Identity and least privilege](../identity/README.md)
