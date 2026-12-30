<img src="./network.svg" width="100%" alt="Jayesh Nikam · Software Engineer II at AWS · Networks and distributed systems" />

<p align="center">
  <a href="https://www.linkedin.com/in/jayesh-nikam/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge" alt="LinkedIn" /></a>
  <a href="https://github.com/jnikam1?tab=repositories"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fapi.github.com%2Fusers%2Fjnikam1&amp;query=%24.public_repos&amp;label=Public%20repos&amp;style=for-the-badge&amp;color=1761a4" alt="Public repositories" /></a>
  <img src="https://komarev.com/ghpvc/?username=jnikam1&amp;style=for-the-badge&amp;color=08786f" alt="Profile views" />
</p>

### नमस्कार! I’m Jayesh 👋

I’m a **Software Engineer II at Amazon Web Services** in the San Francisco Bay Area. I work on network infrastructure, from the C code that processes packets to the Java and Python services that manage changes across the network.

I plan rollouts, build alerts for the engineers on call and mentor teammates. In design reviews, I like to ask **what keeps working when a dependency goes offline?**

<img src="./toolkit.svg" width="100%" alt="C, Java, Python, Linux, AWS, DynamoDB, Git and Bash" />

<details>
<summary><b>Watch a load balancer route around a failed server</b></summary>

In this round robin example, each server takes a turn. When B fails a health check, A and C share new requests until B recovers.

<img src="./edge-lab.svg" width="100%" alt="An animated load balancer skips B while it is offline, then adds it back to the rotation." />

[View the animation source](https://github.com/jnikam1/jnikam1/blob/main/edge-lab.svg?plain=1)

</details>

### After hours

When I’m off the clock, I play pickleball and build apps for fun. This skyline maps my public GitHub activity.

<img width="100%" src="https://raw.githubusercontent.com/jnikam1/jnikam1/skyline/skyline.svg" alt="San Francisco at sunset. Reflections in the water show my public contributions by week over the past year." />

Each reflection is a week of contributions. The busiest week lights up in gold. [How the skyline updates](https://github.com/jnikam1/jnikam1/blob/main/skyline.py)

<details>
<summary><b>Explore my hobby projects</b></summary>

* [Court Edge](https://github.com/jnikam1/court-edge) pairs live sports scores with prediction market prices.
* [Har Paisa](https://github.com/jnikam1/usd-rs-tracking) compares how many rupees arrive in India after transfer fees.
* [Advisory Board](https://github.com/jnikam1/advisory-board) lets me pitch an idea to six AI personas and compare their critiques.
* [Weather Station](https://github.com/jnikam1/IoT---Weather-Station) puts temperature, humidity and air pressure readings on a tiny OLED display.

<details>
<summary>One bug from Court Edge · Why keep a 26¢ quote when an 86¢ quote arrives next?</summary>

The 86¢ quote was ten minutes older. A slow response could overwrite the current price and make a loss look like a gain. Court Edge now compares timestamps before accepting an update.

<img src="./quotes.svg" width="100%" alt="A 26¢ quote from 12:10 stays on screen when an older 86¢ quote arrives late." />

[Timestamp check](https://github.com/jnikam1/court-edge/blob/60980b8fbe184212cf1e980084c4ea8f04c5ab6d/assets/app.js#L333-L349) · [Regression test](https://github.com/jnikam1/court-edge/blob/60980b8fbe184212cf1e980084c4ea8f04c5ab6d/scripts/audit-checks.js#L69-L80)

</details>
</details>

---

[LinkedIn](https://www.linkedin.com/in/jayesh-nikam/) · [Profile source](https://github.com/jnikam1/jnikam1) · [Skyline runs](https://github.com/jnikam1/jnikam1/actions/workflows/skyline.yml) · He/him
