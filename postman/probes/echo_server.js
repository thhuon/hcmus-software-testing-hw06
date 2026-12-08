// Local listener for the pre-run of the pool A requests: answers every request with what it received.
// Usage: node echo_server.js [port]   (default 3999, bound to 127.0.0.1 only)
const http = require('http');
const port = Number(process.argv[2] || 3999);
http.createServer((req, res) => {
  const chunks = [];
  req.on('data', c => chunks.push(c));
  req.on('end', () => {
    const body = Buffer.concat(chunks);
    res.setHeader('Content-Type', 'application/json');
    res.end(JSON.stringify({ method: req.method, url: req.url, headers: req.headers,
                             bodyLength: body.length, body: body.toString('utf8') }));
  });
}).listen(port, '127.0.0.1', () => console.log(`echo server on 127.0.0.1:${port}`));
