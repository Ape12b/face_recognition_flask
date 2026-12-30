import unittest
from stream_frames import generate_frames


class Camera:
    def __init__(self):
        self.frames = iter([(True, 0), (True, 1), (False, None)])
        self.release_count = 0

    def read(self):
        return next(self.frames)

    def release(self):
        self.release_count += 1


class Buffer:
    def tobytes(self):
        return b"fake jpeg"


class StreamTests(unittest.TestCase):
    def test_camera_opened_lazily_and_released_on_close(self):
        camera = Camera()
        created = []

        def factory():
            created.append(True)
            return camera

        gen = generate_frames(factory, lambda ext, f: (True, Buffer()))
        self.assertEqual(created, [])
        self.assertIn(b"fake jpeg", next(gen))
        gen.close()
        self.assertEqual(camera.release_count, 1)

    def test_skips_bad_encoding_and_releases_at_end(self):
        camera = Camera()
        gen = generate_frames(lambda: camera, lambda ext, f: (f != 0, Buffer()))
        self.assertEqual(len(list(gen)), 1)
        self.assertEqual(camera.release_count, 1)

    def test_release_on_encoding_error(self):
        camera = Camera()

        def broken(ext, frame):
            raise ValueError("encoding failed")

        with self.assertRaises(ValueError):
            next(generate_frames(lambda: camera, broken))
        self.assertEqual(camera.release_count, 1)


if __name__ == "__main__":
    unittest.main()
