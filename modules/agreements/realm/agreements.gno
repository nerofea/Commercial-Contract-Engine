package agreements

// Draft Gno realm: accounting only, no token custody.
// Deployment requires a registered realm path and a compatible Onyx toolchain.
type Agreement struct {
    Owner address
    Amount int64
    Approved bool
}
var agreements = map[string]Agreement{}
func Create(cur realm, id string, amount int64) {
    if id == "" || amount <= 0 { panic("invalid agreement") }
    if _, exists := agreements[id]; exists { panic("duplicate") }
    agreements[id] = Agreement{Owner:cur.Previous().Address(), Amount:amount}
}
func Approve(cur realm, id string) {
    a, ok := agreements[id]
    if !ok || a.Owner != cur.Previous().Address() { panic("unauthorized") }
    a.Approved = true
    agreements[id] = a
}
func IsApproved(id string) bool { return agreements[id].Approved }
