def check(d):
    if not isinstance(d["approvers"],list) or not isinstance(d["approvals"],list): raise ValueError("arrays required")
    allowed=set(d["approvers"]); approvals=set(d["approvals"]); threshold=d["threshold"]
    if type(threshold) is not int or not 1<=threshold<=len(allowed): raise ValueError("invalid threshold")
    if not approvals<=allowed: raise ValueError("unknown approver")
    return {"approved":len(approvals)>=threshold,"count":len(approvals),"mode":"simulation; identities not authenticated"}
