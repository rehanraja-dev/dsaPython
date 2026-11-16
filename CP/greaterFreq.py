def next_greater_frequency(arr):
    freq = {}

    for num in arr:
        freq[num] = freq.get(num, 0) + 1

    result = []

    for i in range(len(arr)):
        ans = -1

        for j in range(i + 1, len(arr)):
            if freq[arr[j]] > freq[arr[i]]:
                ans = arr[j]
                break

        result.append(ans)

    return result


arr = [1, 1, 2, 3, 4, 2, 1]
print(next_greater_frequency(arr))
