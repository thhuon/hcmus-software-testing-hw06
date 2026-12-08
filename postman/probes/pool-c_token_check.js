// Offline check of the pool C pre-run tokens (no backend).
// Reads the tokens that the echo listener received (request S2 of postman/probes/pool-c_prerun.postman_collection.json)
// from a Newman JSON report, and verifies each one with jsonwebtoken from the backend's node_modules
// and the key of code-facts.md (JWT key row: server.js l. 9, commit 85af3ba; HS256 is the jsonwebtoken default).
// Usage: node postman/probes/pool-c_token_check.js <report.json>
const fs = require('fs');
const path = require('path');
const jwt = require(path.resolve(__dirname, '../../eshop-sut/backend/node_modules/jsonwebtoken'));
const KEY = 'super_secret_key_that_should_not_be_here';

const report = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const exec = report.run.executions.find(e => e.item.name.startsWith('S2 '));
if (!exec) { console.log('S2 execution not found in the report'); process.exit(2); }
const echoed = JSON.parse(Buffer.from(exec.response.stream.data).toString('utf8'));
const h = echoed.headers;
const tokens = {
  user: h['x-probe-user-token'],
  control: h['x-probe-control-token'],
  expired: h['x-probe-expired-token'],
  forged: h['x-probe-forged-token'],
};
console.log('report:', process.argv[2]);
console.log('jsonwebtoken version:', require(path.resolve(__dirname, '../../eshop-sut/backend/node_modules/jsonwebtoken/package.json')).version);
console.log('check time (s):', Math.floor(Date.now() / 1000));

let failed = 0;
const verify = (label, token) => {
  const dec = jwt.decode(token, { complete: true });
  console.log(`\n[${label}] token: ${token}`);
  console.log(`[${label}] decoded header: ${JSON.stringify(dec && dec.header)} payload: ${JSON.stringify(dec && dec.payload)}`);
  try {
    const p = jwt.verify(token, KEY);
    console.log(`[${label}] jwt.verify: OK ${JSON.stringify(p)}`);
    return { ok: true, dec };
  } catch (e) {
    console.log(`[${label}] jwt.verify: ${e.name}: ${e.message}${e.expiredAt ? ' (expiredAt ' + e.expiredAt.toISOString() + ')' : ''}`);
    return { ok: false, err: e, dec };
  }
};
const check = (name, cond) => { console.log(`CHECK ${cond ? 'PASS' : 'FAIL'} ${name}`); if (!cond) failed++; };

const u = verify('sample user token (sandbox-signed stand-in for a login token)', tokens.user);
check('sample user token verifies (CryptoJS HS256 signature accepted by jsonwebtoken)', u.ok);

const c = verify('P10 control, exp = now + 3600', tokens.control);
check('P10 control token verifies', c.ok);
check('P10 control header alg == HS256', c.dec && c.dec.header.alg === 'HS256');
check('P10 control payload keys == id, role, exp', c.dec && JSON.stringify(Object.keys(c.dec.payload)) === '["id","role","exp"]');

const x = verify('P9 expired, exp = now - 3600', tokens.expired);
check('P9 expired token -> TokenExpiredError', !x.ok && x.err.name === 'TokenExpiredError');
check('P9 expired header alg == HS256', x.dec && x.dec.header.alg === 'HS256');
check('P9 expired payload keys == id, role, exp', x.dec && JSON.stringify(Object.keys(x.dec.payload)) === '["id","role","exp"]');
check('P9 expired payload id, role == sample (9999, user)', x.dec && x.dec.payload.id === 9999 && x.dec.payload.role === 'user');

const f = verify('P11 forged, role -> admin, signature kept', tokens.forged);
check('P11 forged token -> JsonWebTokenError: invalid signature', !f.ok && f.err.name === 'JsonWebTokenError' && f.err.message === 'invalid signature');
check('P11 forged decoded payload role == admin', f.dec && f.dec.payload.role === 'admin');
const up = tokens.user.split('.'), fp = tokens.forged.split('.');
check('P11 forged header part == user header part', up[0] === fp[0]);
check('P11 forged signature part == user signature part', up[2] === fp[2]);
check('P11 forged payload == user payload except role', f.dec && JSON.stringify(Object.assign({}, jwt.decode(tokens.user), { role: 'admin' })) === JSON.stringify(f.dec.payload));

console.log(`\n${failed} check(s) failed`);
process.exit(failed ? 1 : 0);
