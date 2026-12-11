// Cloudflare Pages Function: POST /api/contact
const out=(status,error)=>Response.json(error?{ok:false,error}:{ok:true},{status});
export async function onRequestPost({request,env}){
  if(request.headers.get('origin')!==new URL(request.url).origin)return out(403,'Request blocked.');
  if(!env.RESEND_API_KEY||!env.CONTACT_TO)return out(503,'The form is not configured yet.');
  let d;try{const t=await request.text();if(t.length>20000)return out(413,'Message too long.');d=JSON.parse(t)}catch{return out(400,'Invalid request.')}
  const v=k=>String(d?.[k]??'').trim(),from=v('from'),subject=v('subject').replace(/[\r\n]+/g,' '),message=v('message');
  if(v('website')||Number(d?.elapsed)<3000)return out(400,'Please wait a moment and try again.');
  if(!/^[^\s@<>,;]+@[^\s@<>,;]+\.[^\s@<>,;]+$/.test(from)||from.length>254||!subject||subject.length>150||message.length<10||message.length>5000)return out(400,'Check your email, subject and message.');
  try{
    if(env.TURNSTILE_SECRET){
      const c=await (await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify',{method:'POST',body:new URLSearchParams({secret:env.TURNSTILE_SECRET,response:v('cf-turnstile-response')})})).json();
      if(!c.success)return out(400,'Spam check failed. Reload and try again.');
    }
    const r=await fetch('https://api.resend.com/emails',{method:'POST',headers:{authorization:`Bearer ${env.RESEND_API_KEY}`,'content-type':'application/json'},
      body:JSON.stringify({from:env.CONTACT_FROM||'InputACR Website <onboarding@resend.dev>',to:[env.CONTACT_TO],reply_to:from,subject:`[InputACR] ${subject}`,text:`From: ${from}\n\n${message}`})});
    return r.ok?out(200):out(502,'The email service did not accept your message.');
  }catch{return out(502,'The email service could not be reached.')}
}
