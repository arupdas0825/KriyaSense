import unittest

from ai.tracking.tracker import CentroidTracker
from ai.yolo.detector import BBox, Detection


def detection(x):
    return Detection("pipette", 90, BBox(x, .1, .1, .1))


class Tracking(unittest.TestCase):
    def test_earlier_frames_are_snapshots(self):
        tracker = CentroidTracker()
        first, = tracker.update([detection(.1)])
        second, = tracker.update([detection(.15)])
        self.assertEqual(first.track_id, second.track_id)
        tracker.update([])
        self.assertEqual(first.bbox.x, .1)
        self.assertEqual(second.misses, 0)

    def test_external_mutation_cannot_move_a_track(self):
        tracker = CentroidTracker()
        candidate = detection(.1)
        old, = tracker.update([candidate])
        old.bbox.x = .7
        candidate.bbox.x = .8
        new, = tracker.update([detection(.1)])
        self.assertEqual(old.track_id, new.track_id)
