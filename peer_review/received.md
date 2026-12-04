# Peer review of Wu's specification

Reviewer: Sepideh Jafarizaveh. I read the draft spec.md for "Science Text-Diagram Comprehension: Directional Cues and Mental Tracing". Below are six places where two people could build the program in two different ways and both builds would still follow the specification as it is written. For each place I say what the sentence is, what the two builds would be, why a reader of the paper would care, and what wording would fix it.

## Entry 1. When the instructions are shown (M3 and Q2)

M3 says that all participants receive the common instruction and that the tracing group "additionally" receives the tracing paragraph. Q1 says the session starts with "the appropriate instructions". The specification does not say how many times the instructions are shown or how they are laid out.

One builder could show both paragraphs once, on one screen, before the hail practice. Another builder could show the common instruction before each of the four topics, and put the tracing paragraph on its own second screen. Both builds follow the text.

This matters because the tracing instruction is the manipulation. In the second build the tracing group reads it four times and on its own screen. A difference between the groups could then come from more exposure, not only from the wording. A reader could not know which build was used.

I suggest this wording: "The instructions are shown once, before the hail practice, on a single screen. The screen has the common paragraph and, in the tracing condition only, the tracing paragraph after it. They are not shown again before the experimental topics." The specification should also say whether the practice is done under the tracing instruction.

## Entry 2. What counts as the Submit action (M5 and Q10)

M5 and Q10 say that the response time ends at the participant's "valid Submit action".

One build could stop the clock when the mouse button goes down on the Submit button. Another could stop it when the button comes up again after the click, or when the participant presses Enter. The two times can differ by about 100 ms, and the difference changes from person to person.

The paper reports submission times, and readers compare them with other studies. They need to know which moment was used.

I suggest: "The response time is the moment the left mouse button is pressed down while the pointer is on the Submit button. The Enter key does not submit." Or choose the other event, but name one of them.

## Entry 3. Changing the chosen option (Q8)

Q8 says the participant "selects exactly one option and submits it" and that the display does not end when an option is "merely selected".

In one build the participant can click another option before Submit, and the answer is the option selected at the moment of Submit. In another build the first option clicked is locked and cannot be changed.

Both builds select exactly one option. But the first build allows changes of mind and the second one does not, and the output (O11) only keeps the final answer, so nobody could see the difference later. Accuracy and response time would not mean the same thing in the two builds.

I suggest: "The participant may change the selected option any number of times before Submit. The recorded response is the option that is selected when Submit is accepted." If changes matter for the analysis, a column that counts them should be added.

## Entry 4. The minimum study time (M4 and Q4)

M4 says study is self-paced and the display stays until the participant selects Continue. Q4 says that "no timer automatically removes them".

In one build the Continue button works from the first frame, so a participant can leave after a fraction of a second. In another build the button only appears or works after a minimum time, for example 10 seconds. Neither build has a timer that removes the materials.

Study time is an outcome in this study (O18). A minimum time changes the short end of the data, and the first build can give very short study times that the analysis has to handle.

I suggest one of these two sentences: "Continue is active from the first frame and there is no minimum study time", or "Continue is disabled for the first N seconds", with N written in seconds and in frames.

## Entry 5. How the seed is used for the blocks of six (D2)

D2 says the order of the six conditions in each block of six participants comes from `random.Random(20261113)` and a starting list in a fixed order.

One script could make one random generator, shuffle a new copy of the list for block 1, and then keep using the same generator for block 2, block 3 and so on. Every block then has its own order. Another script could make a new generator with the same seed for every block. Then every block has the same order, and the assignment repeats every six participants.

Both scripts give each condition once in every block and 35 times in total, so the D2 check would PASS for both. But in the second one, participants 1, 7, 13 and so on always get the same condition. If people sign up over a semester, this puts a pattern into the schedule.

I suggest: "The generator makes one random.Random(20261113) object. For each block of six, from block 1 to block 35 in order, it shuffles a new copy of the starting list with that same object. It is not seeded again." A check that the 35 blocks are not all the same should be added.

## Entry 6. Where the correct answers are (D6 and D7)

D7 says each memory and inference item has four options, A to D, and one correct option. D6 fixes the order of the items, but nothing says where the correct option is or whether the options keep their order.

One build could spread the correct answer evenly over A, B, C and D, and show the options in the same order for everyone. Another build could have most correct answers at B or C, or shuffle the options for each participant.

Both builds follow D7. If the key is not balanced, guessing and letter habits can affect accuracy. If the options are shuffled, the item is not exactly the same for everyone, so accuracy cannot be compared easily.

I suggest: "Across the 32 experimental memory and inference items, the correct option is A, B, C and D equally often (8 each). The options keep the same order for every participant and are never shuffled."

## What is already clear

The specification is clear about the number of rows (53), the order of the four topics, the 1 to 5 labels of the judgment of understanding, the 500 ms fixation counted in frames, and the limits of the timing (it says that a flip is not the light on the screen). The six entries above are the places where I could build the program in two ways and still pass the checks as they are written.
