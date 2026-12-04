# Start here for capstone recording

The three read-aloud scripts are rehearsal drafts. Bracketed cues identify the lines that depend on your own answers, the GitHub prediction commit, or the final test. Wait to record final takes until those lines have been filled and the numbers have been verified.

## Do this first

Write one short prediction independently, with AI off. Use the proposed maximum loss from an NVDA-only shock as your one changed input. The starting limit is 5% of the whole portfolio's value. Pick a different percentage yourself. Two questions matter: how much NVDA do you think the loss limit alone will allow, and will the app still say to defer NVDA or permit paper admission? A direction is enough for the weight. Save your original wording and paste it in chat. Keep the scenario unrun until the prediction is committed to GitHub.

GitHub login and admin access to the course submission fork were verified. The fork is public. Keep personal details and private Edition A notes outside the repository.

The assignment names Purdue GenAI Studio as the primary route and explicitly allows a documented manual protocol if the API fails. The live route was unavailable in this session because it had no Purdue API configuration. The manual run already has the exact prompt and verbatim output and passed the app's quote check. The student review of its inference still needs to be added.

## Rehearse

1. Open the capstone folder in VS Code. Open the following files with Ctrl+P in this order. Use the indicated script when recording.

   | Video | Script | Evidence to open |
   | --- | --- | --- |
   | 1 · Build with AI | [Read aloud](video-1-read-aloud.md) | `outputs/manual-ai-record.json`, `evidence_review.py`, final locked record |
   | 2 · Technical | [Read aloud](video-2-read-aloud.md) | `README.md`, `analysis.py`, `evidence_review.py`, `test_capstone.py`, terminal, app |
   | 3 · Committee | [Read aloud](video-3-read-aloud.md) | Live browser app, followed by memo if useful |

2. Start the app from Windows PowerShell and keep that terminal open. Open the local URL shown in the terminal. Leave the app at its baseline with the decision and four metric cards visible.

~~~powershell
Set-Location 'C:\Users\13177\FIN43900-Fall2026\projects\capstone'
& .\.venv\Scripts\python.exe -m streamlit run app.py
~~~

3. Open a second PowerShell terminal in the same directory. Run the test command once to rehearse. Running these baseline tests is separate from the locked exercise.

~~~powershell
& .\.venv\Scripts\python.exe .\test_capstone.py
~~~

4. Set your recorder to capture the display plus microphone and webcam. Position your face inset away from the price and decision cards. Hide notifications and close credential screens. Keep the script on a second screen, phone, or printed page. Record and replay 15 seconds before a full take.
5. For Video 3, start recording with the live app already in view. For Video 2, start on the README in VS Code and capture the entire display for the terminal-to-browser switch. For Video 1, show the AI evidence record and the original prediction permalink when the script calls for them.
6. Aim for 4–5 minutes for Video 1, 6–8 minutes for Video 2, and 5–6 minutes for Video 3. The capstone caps are 6, 10, and 8 minutes respectively. Use the time for pointing at evidence and navigating. Replay each take and check that your face, disclosures, and evidence are audible and visible.

## After recording

1. Upload the three videos to YouTube Studio as **Unlisted**, or **Public** if you choose. [YouTube visibility settings](https://support.google.com/youtube/answer/157177)
2. In YouTube Studio, open **Subtitles**, select the video, and add or edit the English captions. Review exact words against the recording. Check NVIDIA/NVDA, WACC, DCF, SEC, names, dates, percentages, and dollars. Turn on captions in playback to confirm. [YouTube captions](https://support.google.com/youtube/answer/2734796)
3. Open each URL in an InPrivate/incognito window and play part of each video. Confirm audio, captions, and accessibility. Send the three URLs, their actual durations, and transcript text or caption files. Send any timestamps you noted. We can extract the index from the transcripts if timestamps are included.
4. Verify grader access to the GitHub repository using the assignment's stated method. With the finalized manifest and Markdown attachments, submit in Brightspace and open the receipt. Keep the receipt privately.
