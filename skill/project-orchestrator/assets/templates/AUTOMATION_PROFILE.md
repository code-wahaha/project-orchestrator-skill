# Automation Profile

<!-- replace: project-specific value -->

| Phase | Mode | Allowed Actions | Approval Gates | Failure Fallback |
|---|---|---|---|---|
| Discovery | Assisted | Recommend defaults and ask high-impact questions | Approve project contract | Return to guided mode |
| Product | Assisted | Draft flows, scope, and acceptance criteria | Approve material scope choices | Pause on ambiguity |
| Design | Guided | Present visual and component options | Approve design direction and tokens | Preserve current design |
| Architecture | Assisted | Recommend stack and boundaries | Approve irreversible choices | Prefer existing patterns |
| Implementation | Assisted | Execute approved milestones | Separate approval for scope change | Stop at last verified checkpoint |
| Verification | Automatic | Run approved local checks | Separate approval for external writes | Report failed checks |
| Release | Guided | Prepare release and rollback instructions | Approve production action | Do not deploy |

High-risk actions always require separate approval: production deployment, payment, destructive data changes, external messages, permission changes, and credential handling.
