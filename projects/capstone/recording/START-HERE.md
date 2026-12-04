# Start here for capstone recording

Read the quoted passages in each script aloud. Bracketed lines tell you what to show.

## 1. Open the updated app

If the app is open, press **Ctrl+R** in the browser. Click **Rerun** if Streamlit offers it. You have the current app if the sidebar shows **Manual response**, **Load recorded manual review**, and **5% / 10%**.

If the page is closed or still shows the old screen, use the PowerShell window that started Streamlit. Press **Ctrl+C** there if an old server is running, then paste these lines. Keep that terminal open and use the Local URL it prints.

~~~powershell
Set-Location 'C:\Users\13177\FIN43900-Fall2026\projects\capstone'
& .\.venv\Scripts\python.exe -m streamlit run app.py
~~~

## 2. Set up Kaltura Capture

Turn on **screen, camera, and microphone**. Make a 15-second test and check that the version you can upload to YouTube shows the app, your face, and clear audio together. Keep the script off the captured screen. [Kaltura capture and export](https://knowledge.kaltura.com/help/troubleshooting-capture)

## 3. Record in this order

| Video | Start here | During the recording |
| --- | --- | --- |
| **3 · Committee · 8 min max** | Start with the live app open and the sidebar budget at **5%**. | Read the two opening statements, give both votes, then scroll to **Illustrative joint stress**. [Read-aloud script](video-3-read-aloud.md) |
| **1 · Build with AI · 6 min max** | Start on the app or README. | In the app, select **Manual response** and click **Load recorded manual review**. Explain your gross-margin check and show the locked prediction. [Read-aloud script](video-1-read-aloud.md) |
| **2 · Technical · 10 min max** | In VS Code, press Ctrl+P, enter projects/capstone/README.md, and start recording on that page. | Follow the five numbered steps. The second terminal is used only when the script reaches the test. [Read-aloud script](video-2-read-aloud.md) |

For Video 2, use a second PowerShell window so Streamlit keeps running.

~~~powershell
Set-Location 'C:\Users\13177\FIN43900-Fall2026\projects\capstone'
& .\.venv\Scripts\python.exe .\test_capstone.py
~~~

**Manual review on camera.** Click **Load recorded manual review** to show the existing reply. To show the exact prompt, expand **Paste a new response**. The recording uses the saved response and your recorded review. Purdue login and a fresh model call are unnecessary.

## 4. Upload and send the links

Upload each video to YouTube as **Unlisted**. Review captions for tickers and numbers, then open each link in a private browser window. Send the three links, actual durations, and transcript text or caption files for the final manifest. [YouTube visibility](https://support.google.com/youtube/answer/157177) · [YouTube captions](https://support.google.com/youtube/answer/2734796)
