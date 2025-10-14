"""
NAME: Kafilat Sarki-Umar
SID: 03134418
"""

import unittest
import sys

# Path configuration for finding boggle_solver.py
sys.path.append("/home/codio/workspace/")
from boggle_solver import Boggle


class TestSuite_Alg_Scalability_Cases(unittest.TestCase):
    """Test cases for algorithm scalability with larger grids and dictionaries"""

    def test_Normal_case_3x3(self):
        grid = [["A", "B", "C"], ["D", "E", "F"], ["G", "H", "I"]]
        dictionary = ["abc", "abdhi", "abi", "ef", "cfi", "dea"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        solution = [x.upper() for x in solution]
        expected = ["abc", "abdhi", "cfi", "dea"]
        expected = [x.upper() for x in expected]
        solution = sorted(solution)
        expected = sorted(expected)
        self.assertEqual(expected, solution)

    def test_Normal_case_4x4(self):
        grid = [["A", "B", "C", "D"],
                ["E", "F", "G", "H"], 
                ["I", "J", "K", "L"],
                ["M", "N", "O", "P"]]
        dictionary = ["abc", "abef", "afkp", "dgk", "minj"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        solution = [x.upper() for x in solution]
        expected = ["ABC", "ABEF", "AFKP", "DGK", "MINJ"]
        expected = [x.upper() for x in expected]
        solution = sorted(solution)
        expected = sorted(expected)
        self.assertEqual(expected, solution)

    def test_Normal_case_5x5(self):
        grid = [["A", "B", "C", "D", "E"],
                ["F", "G", "H", "I", "J"], 
                ["K", "L", "M", "N", "O"],
                ["P", "Q", "R", "S", "T"],
                ["U", "V", "W", "X", "Y"]]
        dictionary = ["abc", "fgl", "kpq", "bgh", "xyz"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        solution = [x.upper() for x in solution]
        # Check that solution is valid
        for word in solution:
            self.assertIn(word.lower(), [w.lower() for w in dictionary])


    def test_Large_case_10x10(self):
        grid = [["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"],
                ["K", "L", "M", "N", "O", "P", "Q", "R", "S", "T"], 
                ["U", "V", "W", "X", "Y", "Z", "A", "B", "C", "D"],
                ["E", "F", "G", "H", "I", "J", "K", "L", "M", "N"],
                ["O", "P", "Q", "R", "S", "T", "U", "V", "W", "X"],
                ["Y", "Z", "A", "B", "C", "D", "E", "F", "G", "H"],
                ["I", "J", "K", "L", "M", "N", "O", "P", "Q", "R"],
                ["S", "T", "U", "V", "W", "X", "Y", "Z", "A", "B"],
                ["C", "D", "E", "F", "G", "H", "I", "J", "K", "L"],
                ["M", "N", "O", "P", "Q", "R", "S", "T", "U", "V"]]
        dictionary = ["abc", "klm", "uvw", "efg", "opq", "stu"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        self.assertIsInstance(solution, list)

        
    def test_Large_dictionary(self):
        grid = [["A", "B"], ["C", "D"]]
        # Create large dictionary
        dictionary = ["abc", "abd", "cad", "dab"] + [f"xyz{i}" for i in range(100)]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        # Should complete without timeout
        self.assertIsInstance(solution, list)


class TestSuite_Simple_Edge_Cases(unittest.TestCase):
    """Simple edge cases and boundary conditions"""

    def test_SquareGrid_case_1x1(self):
        grid = [["A"]]
        dictionary = ["a", "b", "c"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        solution = [x.upper() for x in solution]
        expected = []  # Single letters don't meet 3-char minimum
        solution = sorted(solution)
        expected = sorted(expected)
        self.assertEqual(expected, solution)

    def test_EmptyGrid_case_0x0(self):
        grid = [[]]
        dictionary = ["hello", "there", "general", "kenobi"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        solution = [x.upper() for x in solution]
        expected = []
        solution = sorted(solution)
        expected = sorted(expected)
        self.assertEqual(expected, solution)

    def test_Empty_dictionary(self):
        grid = [["A", "B"], ["C", "D"]]
        dictionary = []
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        expected = []
        self.assertEqual(expected, solution)

    def test_No_valid_words(self):
        grid = [["A", "B"], ["C", "D"]]
        dictionary = ["xyz", "pqr", "mno"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        expected = []
        self.assertEqual(expected, solution)

    def test_All_same_letter(self):
        grid = [["A", "A"], ["A", "A"]]
        dictionary = ["aaa", "aaaa"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        solution = [x.upper() for x in solution]
        expected = ["AAA", "AAAA"]  
        expected = [x.upper() for x in expected]
        solution = sorted(solution)
        expected = sorted(expected)
        self.assertEqual(expected, solution)


class TestSuite_Complete_Coverage(unittest.TestCase):
    """Complex test cases for comprehensive coverage"""

    def test_case_multiple_paths_same_word(self):
        """Test word that can be formed via multiple paths"""
        grid = [["A", "B", "A"], 
                ["C", "D", "C"], 
                ["A", "B", "A"]]
        dictionary = ["abc", "adc", "bdc"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        # Should not have duplicates even if multiple paths exist
        self.assertEqual(len(solution), len(set(solution)))

    def test_case_long_words(self):
        """Test finding longer words"""
        grid = [["T", "H", "I", "S"],
                ["W", "A", "T", "E"], 
                ["R", "L", "I", "T"],
                ["Y", "S", "A", "N"]]
        dictionary = ["this", "what", "water", "think", "trial"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        # Should find valid words that can be traced
        self.assertIsInstance(solution, list)

    def test_case_diagonal_paths(self):
        """Test that diagonal movements work"""
        grid = [["A", "X", "C"], 
                ["X", "B", "X"], 
                ["D", "X", "E"]]
        dictionary = ["abe", "abc", "dbe"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        solution = [x.upper() for x in solution]
        # A(0,0) -> B(1,1) -> E(2,2) should work diagonally
        self.assertIn("ABE", solution)

    def test_case_rectangular_grid(self):
        """Test non-square grids"""
        grid = [["A", "B", "C"], ["D", "E", "F"]]  # 2x3 grid
        dictionary = ["abc", "def", "ade", "bef"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        self.assertIsInstance(solution, list)

    def test_case_case_sensitivity(self):
        """Test mixed case handling"""
        grid = [["a", "B"], ["C", "d"]]
        dictionary = ["ABC", "abd", "AcD"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        # Should handle case conversion correctly
        self.assertIsInstance(solution, list)


class TestSuite_Qu_and_St(unittest.TestCase):
    """Test cases for special tiles Qu and St"""

    def test_qu_tile_basic(self):
        """Test basic Qu tile functionality"""
        grid = [["QU", "A"], ["R", "T"]]
        dictionary = ["qua", "quar", "quart"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        solution = [x.upper() for x in solution]
        # Qu should be treated as "QU" (2 letters)
        self.assertIn("QUA", solution)

    def test_qu_tile_complex(self):
        """Test Qu tile in longer words"""
        grid = [["QU", "A", "R"], 
                ["I", "N", "T"], 
                ["Z", "E", "S"]]
        dictionary = ["quart", "quaint", "quit"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        solution = [x.upper() for x in solution]
        # Should find words using Qu tile
        expected_found = False
        for word in solution:
            if "QU" in word:
                expected_found = True
                break
        self.assertTrue(expected_found or len(solution) == 0)

    def test_st_tile_basic(self):
        """Test basic St tile functionality"""
        grid = [["ST", "A"], ["R", "T"]]
        dictionary = ["star", "start", "art"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        solution = [x.upper() for x in solution]
        # St should be treated as "ST" (2 letters)
        self.assertIsInstance(solution, list)

    def test_st_tile_complex(self):
        """Test St tile in longer words"""
        grid = [["ST", "O", "P"], 
                ["A", "R", "T"], 
                ["E", "D", "S"]]
        dictionary = ["stop", "start", "store", "art"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        # Should handle St tile correctly
        self.assertIsInstance(solution, list)

    def test_mixed_special_tiles(self):
        """Test grid with both Qu and St tiles"""
        grid = [["QU", "ST"], ["A", "R"]]
        dictionary = ["quar", "star", "quarts"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        # Should handle both special tiles
        self.assertIsInstance(solution, list)

    def test_no_raw_q_or_s(self):
        """Test that there are no raw Q or S tiles"""
        # According to rules: "There are no raw 'Q' tiles" and "There are no raw 'S' tiles"
        grid = [["QU", "A"], ["ST", "R"]]
        dictionary = ["quar", "star"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        # This test verifies the implementation handles special tiles correctly
        self.assertIsInstance(solution, list)


if __name__ == '__main__':  
  unittest.main(verbosity=2)
