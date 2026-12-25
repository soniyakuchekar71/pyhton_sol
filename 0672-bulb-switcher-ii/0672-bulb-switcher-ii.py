
class Solution:
    def flipLights(self, n: int, presses: int) -> int:

        if presses == 0:
            return 1

        n = min(n, 3)

        start = (1, 1, 1)

        buttons = [
            (1, 1, 1),  # Button 1: All
            (0, 1, 0),  # Button 2: Even
            (1, 0, 1),  # Button 3: Odd
            (1, 0, 0)   # Button 4: 1, 4, 7...
        ]

        states = {start}

        for _ in range(presses):

            new_states = set()

            for state in states:

                for button in buttons:

                    new_state = tuple(
                        state[i] ^ button[i]
                        for i in range(n)
                    )

                    new_states.add(new_state)

            states = new_states

        return len(states)
