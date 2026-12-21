class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        max_a = 0
        max_b = 0
        max_c = 0

        for triplet in triplets:
            if triplet == target:
                return True
            if (triplet[0] > target[0]) or (triplet[1] > target[1]) or (triplet[2] > target[2]):
                continue

            max_a = max(max_a, triplet[0])
            max_b = max(max_b, triplet[1])
            max_c = max(max_c, triplet[2])

            if [max_a, max_b, max_c] == target:
                return True

        return False