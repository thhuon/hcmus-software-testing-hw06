// Raw TCP listener for the pool B pre-run, run 2: answers each HTTP request with the header lines exactly as received
// (no trimming, duplicates kept) and the body bytes in hex. Same JSON shape as postman/probes/echo_server.js plus
// listener, headerLines, bodyHex. Bound to 127.0.0.1 only.
const net = require('net');
const port = Number(process.argv[2] || 3998);
net.createServer(sock => {
  let buf = Buffer.alloc(0), done = false;
  sock.on('data', d => {
    if (done) return;
    buf = Buffer.concat([buf, d]);
    const he = buf.indexOf('\r\n\r\n');
    if (he < 0) return;
    const lines = buf.slice(0, he).toString('latin1').split('\r\n');
    const [method, url] = lines[0].split(' ');
    const headerLines = lines.slice(1).map(l => { const i = l.indexOf(':');
      return { name: l.slice(0, i), rawValue: l.slice(i + 1), lineHex: Buffer.from(l, 'latin1').toString('hex') }; });
    const find = n => headerLines.find(h => h.name.toLowerCase() === n);
    const len = find('content-length') ? Number(find('content-length').rawValue.trim()) : 0;
    if (buf.length < he + 4 + len) return;
    done = true;
    const body = buf.slice(he + 4, he + 4 + len);
    const headers = {}; headerLines.forEach(h => { headers[h.name.toLowerCase()] = h.rawValue.trim(); });
    const te = find('transfer-encoding');
    const out = JSON.stringify({ listener: 'raw', method, url, headers, headerLines, transferEncoding: te ? te.rawValue : null,
                                 bodyLength: body.length, body: body.toString('utf8'), bodyHex: body.toString('hex') });
    console.log(new Date().toISOString(), method, url, JSON.stringify(headerLines.map(h => h.name + ':' + h.rawValue)), 'bodyHex', body.toString('hex'));
    sock.end('HTTP/1.1 200 OK\r\nContent-Type: application/json\r\nContent-Length: ' + Buffer.byteLength(out) +
             '\r\nConnection: close\r\n\r\n' + out);
  });
}).listen(port, '127.0.0.1', () => console.log('raw listener on 127.0.0.1:' + port));
