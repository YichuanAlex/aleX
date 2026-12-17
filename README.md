<p align="center">
  <a href="https://alexalwayswithme.com/?lang=en">
    <img src="./assets/aleX-Lockup-2560x1440.png" width="100%" alt="aleX at a sunlit desk with a laptop, headphones and three small companions">
  </a>
</p>

<p align="center">
  <a href="https://alexalwayswithme.com/download?lang=en"><strong>Download aleX</strong></a> ·
  <a href="https://alexalwayswithme.com/?lang=en#product-tour">Interactive tour</a> ·
  <a href="https://alexalwayswithme.com/help?lang=en">Help</a> ·
  <a href="./readme_CN.md">简体中文</a>
</p>

<p align="center">
  <a href="https://github.com/YichuanAlex/aleX/stargazers"><img src="https://img.shields.io/github/stars/YichuanAlex/aleX?style=flat&amp;label=Stars&amp;labelColor=25223B&amp;color=7844D5&amp;logo=github&amp;logoColor=white" alt="GitHub stars"></a>
  <a href="https://github.com/YichuanAlex/aleX/forks"><img src="https://img.shields.io/github/forks/YichuanAlex/aleX?style=flat&amp;label=Forks&amp;labelColor=25223B&amp;color=7140CE&amp;logo=github&amp;logoColor=white" alt="GitHub forks"></a>
  <a href="https://github.com/YichuanAlex/aleX/graphs/contributors"><img src="https://img.shields.io/github/contributors/YichuanAlex/aleX?style=flat&amp;label=Contributors&amp;labelColor=25223B&amp;color=7844D5&amp;logo=github&amp;logoColor=white" alt="Repository contributors"></a>
  <a href="https://github.com/YichuanAlex/aleX/commits/main/"><img src="https://img.shields.io/github/last-commit/YichuanAlex/aleX?style=flat&amp;label=Last%20commit&amp;labelColor=25223B&amp;color=6941C6&amp;logo=github&amp;logoColor=white" alt="Last commit"></a>
</p>

# aleX

aleX transcribes and translates conversations on macOS, Windows and Linux. Keep your call open in Zoom, Teams or Google Meet. In a separate window, aleX shows what people are saying and answers questions using the conversation and the files you choose.

“What did we agree on for the pilot?” Ask once across your saved conversations, then click the citation to read the original exchange.

<p align="center">
  <a href="https://alexalwayswithme.com/product-ui/index.html?scene=search&amp;lang=en&amp;theme=light">
    <picture>
      <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="./assets/demo/search-en-dark.png">
      <source media="(prefers-reduced-motion: reduce)" srcset="./assets/demo/search-en-light.png">
      <source media="(prefers-color-scheme: dark)" srcset="./assets/demo/search-en-dark.webp">
      <img src="./assets/demo/search-en-light.webp" width="100%" alt="Search saved conversations for the pilot decision, then open the cited transcript.">
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://alexalwayswithme.com/product-ui/index.html?scene=search&amp;lang=en&amp;theme=light"><strong>Try conversation search ↗</strong></a> · Mac demo with sample conversations
</p>

## Get started

[Download the current preview](https://alexalwayswithme.com/download?lang=en) for your computer. Speech recognition models are included. You’ll find a SHA-256 checksum beside each download.

| Platform | Processors | Installation |
| --- | --- | --- |
| macOS 13.3 or later | Apple silicon, Intel | Open the DMG and drag aleX to Applications, or use the PKG installer. |
| Windows 10 or 11 | x64, x86, ARM64 | Run the EXE or extract the ZIP. WebView2 is required. |
| Ubuntu 24.04+ or compatible Linux | x64, ARM64 | Choose DEB, RPM or TAR.GZ. Requires GTK 3, WebKitGTK 4.1 and audio libraries. |

1. **Open aleX and sign in.** Follow the permission prompts. On macOS, allow Accessibility, Screen Recording and Microphone access in System Settings → Privacy & Security.
2. **Choose a plan or connect your own API.** The [seven-day trial](https://alexalwayswithme.com/pricing?lang=en) includes 150 minutes shared between Interview and Meeting. It requires a payment card and renews on the monthly plan you select unless you cancel before the first charge. Paid plans cover all five modes.
3. **Start a meeting.** Choose **Meeting**, enter a topic, pick your role and add the agenda to **Notes**. Choose a translation language if needed, then click **Start meeting**. To test transcription, play a short podcast clip through your computer’s audio.

<details>
<summary><strong>Use your own model API</strong></summary>

After card verification, you can use your own API during the trial, while subscribed or after your plan ends. Your provider bills you for this usage.

Open **Settings → Custom API**, choose a provider template and enter your API key and text model ID. For screenshots, choose a vision model that accepts images. Test the connection and click **Save all settings**. See the [provider setup guide](https://alexalwayswithme.com/help/model-api?lang=en) for endpoints and model names.

</details>

## Meeting

> We still have two API dependencies to review. Could we go through them on Thursday?

Sam proposes a date for the review. Just below that line, aleX suggests two questions to ask before everyone leaves the call. Who owns each API? What needs to be ready by Thursday?

<p align="center">
  <a href="https://alexalwayswithme.com/product-ui/index.html?scene=meeting&amp;lang=en&amp;theme=light">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/screenshots/meeting-en-dark.png">
      <img src="./assets/screenshots/meeting-en-light.png" width="100%" alt="Meeting in the Mac demo. The transcript and a suggested follow-up are on the left. A draft and Meeting Q&A are on the right.">
    </picture>
  </a>
</p>

**During the call**, translations appear beneath each speaker’s words. Select **Explain latest turn** for a closer look at a comment, or ask *What next steps did we agree on?* in **Meeting Q&A**. You can pause and resume recording without closing the meeting.

**After the call**, the recap separates decisions, action items and open questions.

**A week later**, open **Settings → Conversation search**. Search for *Thursday*, or choose **Ask AI to find it** and ask *Which meeting covered the API review?* Filter by date or session type, then choose **Open original and context** to read the exchange.

## Interview

> How did you decide what belonged in the first release?

Enter the company, role and job description, then select your résumé and project retrospective. In this example, aleX suggests starting with the task users needed to finish. The retrospective helps you explain which dependencies affected the release and what you learned from the pilot.

<p align="center">
  <a href="https://alexalwayswithme.com/product-ui/index.html?scene=interview&amp;lang=en&amp;theme=light">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/screenshots/interview-en-dark.png">
      <img src="./assets/screenshots/interview-en-light.png" width="100%" alt="Interview in the Mac demo. A question about release scope appears beside the candidate’s notes and screenshot controls.">
    </picture>
  </a>
</p>

For a coding question, attach screenshots of the problem and test cases, then add a constraint like *Use Python with constant extra space.* Follow-up questions can refer to the selected materials and recent answers.

You can save instructions in **Settings → General → Custom instructions**. For example, *Start with my part of the project. Give one example of a trade-off I made.*

## HR Interview, Sales and Focus

| Mode | During the session | Afterwards |
| --- | --- | --- |
| **HR Interview** | Prepare questions from the role and candidate background. Attach an observation to the candidate’s own words. | Interview notes with source passages you can reopen and questions for the next round. |
| **Sales** | Add the customer’s goals and product notes. Mark objections, commitments and next steps as they come up. | A follow-up email draft and notes you can copy into your CRM. |
| **Focus** | Set a goal and timer. Record progress, blockers and decisions as you work. | A task recap and next actions based on the notes you entered. |

You can export HR Interview and Sales documents as Markdown. Focus works from your written updates, with no screen or audio capture.

## Files, sync and screen sharing

- **Session files.** Add a résumé under **Resume** and project documents under **Local knowledge** in Settings. Choose which files to use each time. Keep one-off notes in the session draft.
- **Account sync.** aleX encrypts your saved materials, conversations and preferences before syncing. Sign in to the same account on another device to restore them, or manage them in [your web account](https://alexalwayswithme.com/account?lang=en).
- **Search and model requests.** Keyword search runs on your device. AI search sends your question and relevant passages to the active model service. Screenshot questions send the images you attach. Read the [privacy policy](https://alexalwayswithme.com/privacy?lang=en).
- **Window controls.** Adjust the text size with **A−** and **A+**. Press <kbd>⌘</kbd> + <kbd>4</kbd> on macOS or <kbd>Ctrl</kbd> + <kbd>4</kbd> on Windows and Linux to hide or show aleX.
- **Screen sharing.** On supported systems, Privacy Display asks the OS to exclude the window from screen sharing. Check the shared view in your calling app.

## Star history and activity

<p align="center">
  <a href="https://www.star-history.com/?repos=YichuanAlex%2FaleX&amp;type=date&amp;legend=top-left">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/YichuanAlex/aleX/readme-stats/assets/stats/stars-en-dark.svg">
      <img width="49%" src="https://raw.githubusercontent.com/YichuanAlex/aleX/readme-stats/assets/stats/stars-en-light.svg" alt="30-day GitHub star history. Open the interactive chart.">
    </picture>
  </a>
  <a href="https://github.com/YichuanAlex/aleX/graphs/commit-activity">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/YichuanAlex/aleX/readme-stats/assets/stats/commits-en-dark.svg">
      <img width="49%" src="https://raw.githubusercontent.com/YichuanAlex/aleX/readme-stats/assets/stats/commits-en-light.svg" alt="Main branch commits per day for the past 30 days. Open GitHub Insights.">
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://www.star-history.com/?repos=YichuanAlex%2FaleX&amp;type=date&amp;legend=top-left">Explore star history ↗</a> ·
  <a href="https://github.com/YichuanAlex/aleX/graphs/commit-activity">Commit activity ↗</a> ·
  <a href="https://github.com/YichuanAlex/aleX/graphs/contributors">Contributors ↗</a>
</p>

The charts refresh daily in UTC. Stars are grouped by the date each current stargazer starred the project. Commits count changes to `main`.

---

[Help center](https://alexalwayswithme.com/help?lang=en) · [Plans and pricing](https://alexalwayswithme.com/pricing?lang=en) · [Contact the aleX team](mailto:alexalwayswithme@gmail.com)
