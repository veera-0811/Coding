class Solution:
    def exclusiveTime(self, n: int, logs: list[str]) -> list[int]:
        exclusive = [0]*n
        call_st = []
        prev_time = 0

        for log in logs:
            parts = log.split(":")
            func_id = int(parts[0])
            event_type = parts[1]
            timestamp = int(parts[2])

            if event_type == "start":
                if len(call_st) > 0:
                    running_func = call_st[-1]
                    elapsed = timestamp - prev_time
                    exclusive[running_func] = exclusive[running_func] + elapsed
                call_st.append(func_id)
                prev_time = timestamp
            else:
                finished_func = call_st.pop()
                elapsed = timestamp - prev_time + 1
                exclusive[finished_func] = exclusive[finished_func] + elapsed
                prev_time = timestamp + 1
        return exclusive
    
# Example Usage
n = 2
logs = ["0:start:0", "1:start:2", "1:end:5", "0:end:6"]
print(Solution().exclusiveTime(n, logs))  # Output: [3, 4]