import random
import unittest
import numpy as np
from art_of_chance.experiments import birthday,collisions,game,inside,running,simulate


class Probability(unittest.TestCase):
    def test_boundaries(self):
        self.assertEqual(birthday(1),0)
        self.assertAlmostEqual(birthday(2),1/365)
        self.assertLess(birthday(22),.5)
        self.assertAlmostEqual(birthday(23),.507297234323985)
        self.assertEqual(birthday(366),1)
        with self.assertRaises(ValueError):
            birthday(0)

    def test_prefix(self):
        np.testing.assert_array_equal(collisions(np.array([[2,1,2],[1,1,0]])),
                                      [[False,False],[False,True],[True,True]])
        np.testing.assert_allclose(running([1,0,1]),[1,.5,2/3])

    def test_geometry(self):
        np.testing.assert_array_equal(inside(np.array([[0,1],[0,0],[1,1]])),[True,True,False])

    def test_doors(self):
        for prize in range(3):
            for pick in range(3):
                opened=set()
                for seed in range(50):
                    host,stay,switch=game(prize,pick,random.Random(seed))
                    opened.add(host)
                    self.assertEqual(stay,prize==pick)
                    self.assertNotEqual(stay,switch)
                self.assertEqual(opened,set(range(3))-{prize,pick})

    def test_replay_and_accuracy(self):
        for x,y in zip(simulate(100,100),simulate(100,100)):
            np.testing.assert_array_equal(x,y)
        heads,curve,fixed,_,pi,stay,switch=simulate()
        self.assertEqual(curve[22],fixed[-1])
        self.assertTrue(np.all(np.diff(curve)>=0))
        for value,target,n in [(heads[-1],.5,100000),(fixed[-1],birthday(23),30000),
                               (pi[-1]/4,np.pi/4,100000),(switch[-1],2/3,100000)]:
            self.assertLess(abs(value-target),5*np.sqrt(target*(1-target)/n))
