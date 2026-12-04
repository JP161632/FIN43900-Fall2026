# Video 2 · Technical walkthrough

**Maximum 10 minutes.** Read only the **Say this** paragraphs aloud. Do the numbered steps in order. Leave your app running in Edge.

## 1. Start recording with the README on screen

1. Click **VS Code**.
2. Press **Ctrl+P**. Paste `projects/capstone/README.md` and press **Enter**.
3. When you see **NVDA Committee Review** at the top of the README, start Kaltura recording. Stay on the README and read this.

**Say this**

> I used ChatGPT to help write and test this app and to review filing evidence through the documented manual response. I reviewed and own the analysis and decision. This is for education and is not investment advice.
>
> This README is where a reviewer starts. It gives the command to run the app and links to the saved result. The app combines my NVIDIA valuation from Project 1 with the portfolio risk method from Project 2.

## 2. Show the code that connects valuation to portfolio risk

1. Stay in **VS Code**. Press **Ctrl+P** again, paste `projects/capstone/analysis.py`, and press **Enter**.
2. Press **Ctrl+F**, type `def downside_cap`, and press **Esc**. This leaves the matching code on screen. Keep it there while you read this.

**Say this**

> This function takes the bear-case value and the reference share price and turns them into a downside percentage. The portfolio uses that downside to limit how much NVIDIA it could hold. At a five percent loss budget, the stress rule by itself allows about six point seven two percent. Other checks can lower the final allowed weight.

## 3. Run the checks on camera

1. Click the **second terminal** you already opened. Leave the terminal running the app alone.
2. Paste these two lines and press **Enter**. Wait for **Ran 9 tests** and **OK**. Leave that result on screen.

~~~powershell
Set-Location 'C:\Users\13177\FIN43900-Fall2026\projects\capstone'
& .\.venv\Scripts\python.exe .\test_capstone.py
~~~

**Say this**

> These checks cover the valuation, portfolio calculations, and what happens when a shared input is invalid. They also check that the app accepts the stored model reply and rejects an altered filing quote. The app passed the tests you can see here.

## 4. Switch to the running app and show what changes

1. Click **Microsoft Edge** on the taskbar, then click the **NVDA Committee Review** tab you already have open.
2. In the left sidebar, click **10%** under **NVDA stress budget**. Leave the top of the app on screen while you read this.

**Say this**

> This is a replay of my locked test. I committed my prediction before the original run. Raising the loss budget from five to ten percent raises the stress-only ceiling from six point seven two to thirteen point four four percent. The final allowed weight is still zero because the share price is above the entry ceiling.

## 5. Show the manual review and end on the joint stress

1. In the left sidebar, click **5%** to return to the baseline.
2. Click **Load recorded manual review**. Point to the filing link and **Driver: gross margin** in the sidebar. Read the first paragraph below.
3. Scroll down the main page to **Illustrative joint stress**. Leave the table visible. Read the last paragraph, then stop recording.

**Say this**

> This loads the saved AI response. The app checks the filing ID and the exact quote. I reviewed whether the explanation applied to our valuation assumptions.
>
> This table shows a separate stress where all four stocks fall together. The paper candidate loses twenty-four point five percent in this scenario, and equal weight loses thirty-seven point three five percent. It shows why a portfolio with zero NVIDIA can still have substantial downside. That is why the memo asks for more testing before the committee relies on the system.
