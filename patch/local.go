package main

import "encoding/base64"

// Only the desktop launcher for this profile can provision a local account.
func (a *App) desktop(c *ctx) (any,error) {
 var q struct{ Token string }
 if c.lan || a.server || a.domain!="" || a.token=="" { return nil,bad(403,"Tylko aplikacja lokalna") }
 if err:=c.body(&q);err!=nil{return nil,err}
 if err:=a.checkToken(c,q.Token);err!=nil{return nil,err}
 s:=a.st
 s.mu.Lock()
 defer s.mu.Unlock()
 const login="oc-lokalny"
 if len(s.db.Users)==0 {
  u:=&User{Login:login,Name:"Operator lokalny",Admin:true,Role:"Dowódca",Desktop12:true,Hash:hashPass(base64.RawURLEncoding.EncodeToString(random(48)))}
  s.db.Users=[]*User{u}
  if err:=s.save();err!=nil{s.db.Users=nil;return nil,err}
 }
 u:=s.user(login)
 if u==nil || !u.Desktop12 || u.Off || u.Wait || u.NewPass || u.TOTP!="" || !u.Admin {return nil,bad(403,"Wymagane logowanie")}
 s.addLog(login,true,"Start z konta lokalnego Windows")
 a.setCookie(c,a.ses.create(login,"",false),0)
 return map[string]bool{"ok":true},nil
}
