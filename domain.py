from modules.allocation.engine import allocate
from modules.milestones.engine import check
OPERATIONS={"allocate":allocate,"milestone-check":check}
EXAMPLES={"allocate":{"total":101,"shares":{"engineering":6000,"owner":4000}},"milestone-check":{"approvers":["a","b","c"],"approvals":["a","b"],"threshold":2}}
