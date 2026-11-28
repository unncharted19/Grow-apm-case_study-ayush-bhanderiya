s=open('src/app2.html').read()
strip=lambda f: open('src/'+f).read().replace("if (typeof module !== 'undefined') module.exports = KV;","").replace("if (typeof module !== 'undefined') module.exports = KVEvals;","")
for tag,f in [('/*WORDLIST*/','wordlist.js'),('/*QR*/','qrcode.js'),('/*ENGINE*/','engine.js'),('/*EVALS*/','evals.js')]:
    s=s.replace(tag,strip(f))
open('dist/v2.html','w').write(s); print(len(s))
