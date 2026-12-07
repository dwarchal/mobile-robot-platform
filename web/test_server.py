import threading
import unittest
import urllib.error
import urllib.request

from server import MAX_V, MAX_W, make_server, parse_cmd


class ParseTest(unittest.TestCase):
    def test_clamps(self):
        self.assertEqual(parse_cmd(b'{"v": 9, "w": -9}'), (MAX_V, -MAX_W))

    def test_rejects_garbage(self):
        for body in (b"", b"[]", b'{"v": 1}', b'{"v": NaN, "w": 0}', b'{"v": null, "w": 0}'):
            with self.assertRaises(ValueError, msg=body):
                parse_cmd(body)


class HttpTest(unittest.TestCase):
    def setUp(self):
        self.got = []
        self.server = make_server(("127.0.0.1", 0), lambda v, w: self.got.append((v, w)))
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.url = f"http://127.0.0.1:{self.server.server_port}"

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()

    def post(self, content_type):
        req = urllib.request.Request(self.url + "/cmd", b'{"v": 0.1, "w": 0.5}',
                                     {"Content-Type": content_type})
        return urllib.request.urlopen(req, timeout=2).status

    def test_command_is_published_once(self):
        self.assertEqual(self.post("application/json"), 204)
        self.assertEqual(self.got, [(0.1, 0.5)])

    def test_cross_site_form_post_is_refused(self):
        with self.assertRaises(urllib.error.HTTPError):
            self.post("text/plain")
        self.assertEqual(self.got, [])

    def test_status(self):
        body = urllib.request.urlopen(self.url + "/status.json", timeout=2).read()
        self.assertIn(b"uptime_s", body)
        page = urllib.request.urlopen(self.url + "/status", timeout=2).read()
        self.assertIn(b"Romi status", page)

    def test_page(self):
        self.assertIn(b"Romi drive", urllib.request.urlopen(self.url + "/", timeout=2).read())


if __name__ == "__main__":
    unittest.main()
