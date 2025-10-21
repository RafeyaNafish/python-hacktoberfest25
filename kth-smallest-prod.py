import bisect

def kth_smallest_product(nums1, nums2, k):
    nums1.sort()
    nums2.sort()
    
    def count_less_equal(x):
        count = 0
        for a in nums1:
            if a >= 0:
                # Positive a: find rightmost b where a*b <= x
                cnt = bisect.bisect_right(nums2, x // a)
            else:
                # Negative a: find leftmost b where a*b <= x
                cnt = len(nums2) - bisect.bisect_left(nums2, (x + (-a-1)) // a)
            count += cnt
        return count
    
    left = min(nums1) * min(nums2)
    right = max(nums1) * max(nums2)
    
    while left < right:
        mid = (left + right) // 2
        if count_less_equal(mid) < k:
            left = mid + 1
        else:
            right = mid
    return left

# --- Example Usage ---
nums1 = [1, 2]
nums2 = [3, 4]
k = 2
print("K-th smallest product:", kth_smallest_product(nums1, nums2, k))
