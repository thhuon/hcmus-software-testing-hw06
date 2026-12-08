// Offline check of the tokens built by the pool B probe (COLLECTION_DESIGN.md §9.5.1, §9.6: B-027, B-028).
// Reads the tokens as the listener received them (Authorization header echoed in the response of P9, P10, P11,
// P11 base in a Newman report.json) and verifies each with the jsonwebtoken library of the system under test and
// the key of the probe collection's bJwtKey (code-facts.md, JWT key row). Sends nothing over the network.
// Usage: node postman/probes/pool-b_token_check.js <report.json> [<probe collection>]
const fs = require('fs');
const path = require('path');
const jwt = require(path.resolve(__dirname, '../../eshop-sut/backend/node_modules/jsonwebtoken'));
const reportPath = process.argv[2];
const collPath = process.argv[3] || path.resolve(__dirname, 'pool-b_prerun.postman_collection.json');
const key = JSON.parse(fs.readFileSync(collPath, 'utf8')).variable.find(v => v.key === 'bJwtKey').value;
const report = JSON.parse(fs.readFileSync(reportPath, 'utf8'));
const received = name => {
  const ex = report.run.executions.find(e => e.item.name.startsWith(name));
  if (!ex) throw new Error('no execution named ' + name);
  const echo = JSON.parse(Buffer.from(ex.response.stream.data).toString('utf8'));
  return echo.headers.authorization.replace(/^Bearer /, '');
};
const b64 = s => Buffer.from(s.replace(/-/g, '+').replace(/_/g, '/'), 'base64');
const now = Math.floor(Date.now() / 1000);
console.log('report', reportPath); console.log('check time (s)', now);
const verify = (t, opts) => { try { return { ok: true, payload: jwt.verify(t, key, opts) }; }
                              catch (e) { return { ok: false, name: e.name, message: e.message }; } };
const show = (label, t) => {
  const [h, p, s] = t.split('.');
  console.log(label, 'header', b64(h).toString(), 'payload', b64(p).toString(), 'signature bytes', b64(s).length);
};
let allMet = true;
const expect = (point, cond, text) => { console.log(point, cond ? 'MET' : 'NOT MET', '-', text); if (!cond) allMet = false; };

const expired = received('P9 '), control = received('P10 '), forged = received('P11 forged'), base = received('P11 base');
show('P9 expired', expired); show('P10 control', control); show('P11 forged', forged); show('P11 base', base);

const r9 = verify(expired), r9sig = verify(expired, { ignoreExpiration: true });
console.log('P9 verify', JSON.stringify(r9)); console.log('P9 verify ignoring exp', JSON.stringify(r9sig));
const p9 = JSON.parse(b64(expired.split('.')[1]).toString());
expect('P9', !r9.ok && r9.name === 'TokenExpiredError', 'expired token refused with TokenExpiredError');
expect('P9', r9sig.ok, 'signature and algorithm accepted when exp is ignored (the refusal comes from exp only)');
expect('P9', p9.id === 9999 && p9.role === 'user' && p9.exp < now, 'payload id 9999, role user, exp < check time');

const r10 = verify(control);
console.log('P10 verify', JSON.stringify(r10));
expect('P10', r10.ok && r10.payload.id === 9999 && r10.payload.exp > now, 'control token verifies, exp > check time');

const r11 = verify(forged), r11base = verify(base);
console.log('P11 verify forged', JSON.stringify(r11)); console.log('P11 verify base', JSON.stringify(r11base));
const sf = b64(forged.split('.')[2]), sb = b64(base.split('.')[2]);
expect('P11', r11base.ok, 'unforged base token verifies');
expect('P11', !sf.equals(sb), 'decoded signature bytes of the forged token differ from the base');
expect('P11', !r11.ok && r11.name === 'JsonWebTokenError' && r11.message === 'invalid signature', 'forged token refused: JsonWebTokenError: invalid signature');

console.log('jsonwebtoken version', require(path.resolve(__dirname, '../../eshop-sut/backend/node_modules/jsonwebtoken/package.json')).version);
console.log(allMet ? 'ALL EXPECTATIONS MET' : 'SOME EXPECTATIONS NOT MET');
process.exit(allMet ? 0 : 1);
