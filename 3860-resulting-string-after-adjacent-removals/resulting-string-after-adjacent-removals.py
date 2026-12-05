class Solution:
    def resultingString(self, s: str) -> str:
        
        st = []

        for ch in s:
            if st:
                diff = abs(ord(st[-1]) - ord(ch))

                if diff == 1 or diff == 25:
                    st.pop()
                    continue

            st.append(ch)

        return ''.join(st)
