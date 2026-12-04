<picture>
  <source media="(max-width: 600px)" srcset="./press/afterimage-mobile.jpg">
  <img src="./press/afterimage.jpg" width="100%" alt="Afterimage by ACHUX21. A face etched in one crimson spiral. Four groups of cuts run along the lower right margin.">
</picture>

*Look along the lower right edge. There’s a word in the print. Keep the first eight cuts in mind.*

I’m Achraf, a Moroccan cybersecurity student in Dalian. I play CTFs and build tools for offensive security research. My current research is on autonomous AI harnesses. I’m interested in the moment one agent’s context window closes and a second agent inherits its notes. Can it still find the evidence behind a claim?

## The carbon copy

Here’s a paper test for an agent harness. You’re the second reader. The first reader left you this copy of the margin. The last cut fell outside the crop.

<img src="./press/carbon-copy.svg" width="100%" alt="Seven cuts, short tall short short tall short short. The eighth is missing.">

A tall cut is a one. A short cut is a zero. Your notebook says `0100100?`. **Would you sign off on a letter?**

<details>
<summary>Compare your reading with the original</summary>

Both <code>H</code> and <code>I</code> fit the copy. On the cover the eighth cut is tall, which gives <code>01001001</code>, an <code>I</code>. Read the other three groups and you get <em>IRIS</em>, the point where the spiral begins.

I want a harness to preserve that question mark across a handoff. If a worker can reopen the original, its note should point to the cut that settled the question. If all it has is the copy, both letters belong in its answer.

You can replay the reading with <code>python3 press/read_margin.py</code>. The reader measures two rows of pixels in the finished JPEG and prints the file’s hash alongside the four bytes. [Inspect the reader](./press/read_margin.py)

</details>

## A change of medium

[![BASIT case notes. One red line passes from a packet trace through an archive into an image.](./press/basit.svg)](https://blog.achux.xyz/posts/1337-local-ctf-basit/)

**BASIT** began for me in a packet capture and ended inside an image, with an encrypted archive in between. The bit I want to remember from a CTF like this is what made me put one tool down and open the next. [Read the BASIT case](https://blog.achux.xyz/posts/1337-local-ctf-basit/) · [Open the CTF notebook](https://github.com/ACHUX21/Writeups)

**regreSSHion** leaves me with a different sort of margin note. My OpenSSH checker can read the release a server advertises. A distribution can backport a fix and keep the upstream version number. To settle that question I’d want the package revision and the distribution’s patch record. [Read the checker](https://github.com/ACHUX21/checker-CVE-2024-6387)

---

*At the terminal* · [A small UNIX shell in C](https://github.com/ACHUX21/simple_shell) · [My particular shade of Hyper purple](https://github.com/ACHUX21/Hyper-dotfile)<br>
*At the press* · [How the portrait gets its spiral](./press/)
