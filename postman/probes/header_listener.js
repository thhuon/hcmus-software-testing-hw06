// prints the raw request line, raw headers and body length of every request; answers 200 {}
const http = require('http');
http.createServer((req, res) => {
  let n = 0; req.on('data', (c) => { n += c.length; });
  req.on('end', () => {
    console.log(new Date().toISOString(), req.method, req.url, JSON.stringify(req.rawHeaders), 'bodyLength', n);
    res.setHeader('Content-Type', 'application/json'); res.end('{}');
  });
}).listen(Number(process.argv[2]), '127.0.0.1');
