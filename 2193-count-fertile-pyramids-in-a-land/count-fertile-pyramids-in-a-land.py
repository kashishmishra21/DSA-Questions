from typing import List


class Solution:

  def countPyramids(self, grid: List[List[int]]) -> int:
    def count(g: List[List[int]]) -> int:
      m, n = len(g), len(g[0])
      # Copy the grid to use as our DP table
      dp = [row[:] for row in g]
      total_plots = 0

      # Traverse from bottom-to-top (excluding the bottommost row)
      for r in range(m - 2, -1, -1):
        for c in range(1, n - 1):
          if dp[r][c] == 1:
            dp[r][c] = 1 + min(
                dp[r + 1][c - 1], dp[r + 1][c], dp[r + 1][c + 1]
            )
            # Add (height - 1) valid pyramids for this apex
            total_plots += dp[r][c] - 1

      return total_plots

    # Count upright pyramids + count inverse pyramids (flipped grid)
    return count(grid) + count(grid[::-1])
