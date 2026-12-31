# Demo test checklist (run before recording and before the mentor session)

Start with `scripts\run_demo.bat` (Windows) or the commands in the README. Tick each line.

## A. Service
- [ ] http://127.0.0.1:8000/health shows `weights_found: true`
- [ ] `python scripts/smoke_test.py photo.jpg` prints three guesses and PASS

## B. Farmer flow (page at http://127.0.0.1:5173)
- [ ] Check an insect: upload a clear photo of one of the 8 insects, pick a description, Identify and send
- [ ] Case screen shows the PHOTO MODEL HINT box with three guesses within a few seconds
- [ ] Upload a photo that is NOT one of the 8 (a leaf, a ladybird, a person): note what it says. Unsure is the good outcome; a confident wrong answer is a known limit to mention in the demo
- [ ] Use the demo example (no photo): case works, no model box appears
- [ ] Stop the model service, send another photo: the page shows "Photo model not reachable" and still works

## C. Officer flow
- [ ] Switch to Officer: new case is in the queue
- [ ] Open it, choose Corrected or Agrees, add a finding and feedback, Approve
- [ ] Switch to Farmer: the reviewed answer is visible
- [ ] AI feedback page: original model hint beside the officer finding

## D. Offline
- [ ] Toggle demo connection to Offline, submit, case says Saved offline; go Online, Send saved cases

## E. Record the failures you saw
Write down any wrong guess you found. Use ONE honestly in the demo as the failure case.
