# Video 1 · How I built it with AI

**Target** 4–5 minutes. **Maximum** 6 minutes. Read the passages aloud. Screen cues and bracketed prompts are preparation notes.

### 0:00 · Open on the app or README

“I used ChatGPT to help plan, implement, document, and test the capstone, and to generate the recorded manual filing review. For this project, I used the documented manual response. I reviewed the evidence and own the analysis and decision. This project is for education and does not provide investment advice.

“The decision is whether to admit NVIDIA to a paper portfolio and at what weight. I began with my earlier valuation and portfolio work. The valuation supplied a range of per-share values. The portfolio work supplied a method for comparing risk across weights. The important change was to connect them. The bear valuation now gives the portfolio a price shock and a starting point for an explicit position limit.”

### 0:55 · Open the manual review and source

“The AI task is to identify a source-backed challenge to the DCF and explain the operating mechanism. Here is the exact prompt and the model reply. The response identifies an NVIDIA annual filing discussion of export controls, inventory, and supply charges. It proposes a possible gross-margin effect. The app checks that the filing ID is valid and the quote matches the stored source. Then the analyst checks the inference and decides whether to accept it.

“I checked the quarterly filing and accepted the explanation as a paper-review risk. The filing confirms that a past H20 charge affected gross margin. I kept our forecast margins as modeled because one historical charge does not show it will recur. The bear case already lowers gross margins and includes a separate one-time ten-billion-dollar operating charge below gross profit. Applying another haircut for the same modeled charge would count it twice.”

[Show the rejected-quote test and the student disposition.]

### 2:10 · Open the original prediction permalink and validation record

[Open the [prediction commit](https://github.com/JP161632/FIN43900-Fall2026/blob/22bee2900531c1d0384e208f155d73e4bf176646/projects/capstone/docs/locked-prediction.md), then the paired results.]

“I predicted that raising the NVDA-only portfolio loss budget from five to ten percent would increase the risk-only weight ceiling and leave the paper decision at defer. The ceiling rose from six point seven two to thirteen point four four percent. The final admissible weight stayed at zero because the price still failed the entry test. Filing evidence was still pending in both runs.”

“I didn’t write down a starting capstone decision before building. The first recorded framing came from our AI-assisted planning on December fourth. It asked whether the committee should admit NVIDIA to the paper portfolio and at what weight. After connecting the valuation to the stress test, I could explain separately why the price ruled out admission and how much weight the stress limit alone would allow.”

### 3:35 · Close on the app

“The app puts the price gate, stress limit, and filing evidence next to each other. At the historical close, the price fails the valuation test even if I accept the filing inference. That is an example of why I made the model's evidence a separate condition. For the next review I would recheck the valuation inputs and look for evidence that the shock and risk budget are appropriate before relying on the sizing decision.”
