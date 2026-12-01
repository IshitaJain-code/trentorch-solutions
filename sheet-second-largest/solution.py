def second_largest(nums: list[int]) -> int:
    """Return the second largest different value, or -1."""
    # TODO: write your solution here
    largest = float('-inf')
    second = float('-inf')

    for num in nums :
        if num > largest :
            second = largest
            largest = num
            
        elif num > second  and num != largest :
            second = num 

    return second if second != float('-inf') else -1
