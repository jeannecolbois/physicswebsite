---
layout: page
title: Resources
permalink: /resources
banner: /assets/images/banners/resources.webp
banner_position: 50% 71%
---

In this part of the website, you will find a very subjective and non-exhaustive selection of links to introductory material, papers, videos and blogs which I enjoyed.

Suggestions welcome!

<nav class="toc" markdown="1">
[Tensor networks](#tensor-networks) \| [Condensed matter](#condensed-matter) \| [Paper complements](#paper-complements) \| [Behind Physics](#behind-physics) \| ["How to's"](#how-tos) \| [Diversity](#diversity) \| [Grenoble](#grenoble) \| [Fun](#fun)
</nav>

<h1 id="tensor-networks">Tensor networks</h1>

**What will you find here?**
Links to introductory material for tensor networks, useful webpages, and a selected introduction to the topic of tensor networks for classical spin systems.

If you are particularly interested in tensor networks for frustrated Ising models, you can have a look at section 2 below and at [my PhD thesis](https://infoscience.epfl.ch/handle/20.500.14299/187568).

The most well-known form of tensor networks are matrix product states (MPS, also known as tensor trains). This representation inspired by quantum information provides a natural language to express Steve White's density matrix renormalisation group method. Tensor networks provide insight in the entanglement structure of wavefunctions, and in the last two decades, generalizations of MPS to higher dimensions have become a tool of choice to simulate two-dimensional frustrated lattices (where quantum Monte Carlo often faces a sign problem). They have proven incomparably useful as a representation to understand, for instance, symmetry-protected topological phases.

## 1. Useful links

#### 1.1. Tutorials and history of tensor networks

- **The tensor network** by Miles Stoudenmire et al.: an overview of existing algorithms, methods and tutorials. <https://tensornetwork.org/>
- **The DMRG (tensor network) website by Tomotoshi Nishino**: up-to-date arXiv list and historical perspective on tensor networks. <http://quattro.phys.sci.kobe-u.ac.jp/dmrg.html>

#### 1.2. Conferences and networks

- **Benasque Entanglement in strongly correlated systems** (every year around Feb/March): <https://www.benasque.org/2023scs/>
- **The European Tensor Network**: organizing yearly tensor networks schools for easy onboarding, and hosting recordings of colloquia held during the pandemic. <https://nextcloud.tfk.ph.tum.de/etn/>
- **The International Quantum Tensor Network**: a program which funded a series of workshops in the field. <https://iqtn.phys.strath.ac.uk/>

#### 1.3. Libraries

- iTensor <https://itensor.github.io/ITensors.jl/dev/> (julia, also available in C++). See also the ITensor discourse which brings extremely helpful insight <https://itensor.discourse.group/>.
- TenPy <https://tenpy.github.io/> (tensor networks in python)
- Tensor4all <https://tensor4all.org/> (c++/python or julia)

#### 1.4. Introductions to tensor networks

Again, see <https://tensornetwork.org/> for an exhaustive list of resources.

- Comprehensive introduction with link to the original formulation by S. White:
  Ulrich Schollwöck, *The density-matrix renormalization group in the age of matrix product states*, Annals of Physics, **326**, (2011) <https://doi.org/10.1016/j.aop.2010.09.012>.
- A video introduction by Philippe Corboz: <https://www.youtube.com/watch?v=xt09nKMKd6M>

## 2. Algorithms for 2D classical systems

It is possible to write partition functions of Hamiltonians for spins on a lattice as a tensor network contraction. I give a few elements below, but see notably the **review:**
Okunishi et al., [Prog. Theor. Exp. Phys. 023A02 (2023)](https://doi.org/10.1093/ptep/ptad018), <https://arxiv.org/pdf/2111.12223>

I also provide an introduction to tensor networks for classical Ising models in [my PhD thesis](https://infoscience.epfl.ch/handle/20.500.14299/187568), in chapter 1.3 and appendix B (which I attempted to make pedagogical). In Chapter 2 of my thesis, focus on the case of frustrated Ising models.

#### 2.1. Writing a partition function as a tensor network

Given a short-range 2D classical Hamiltonian, we can write its partition function as a 2D tensor network.

The essential idea is to associate a local tensor (called T here) to each Boltzmann weight. In Chapter 1.3. of my thesis, I provide an overview of this approach.

The two essential sketches are shown below. Fig. 1.5. demonstrates how the partition function of the 1D Ising model can be written as a tensor network, and Fig. 1.6 how to extend this to the 2D square lattice Ising model.

<figure><img src="{{ '/assets/images/resources/fig-1-5.png' | relative_url }}" alt="Fig. 1.5: partition function of the 1D Ising model as a tensor network" loading="lazy"></figure>
<figure><img src="{{ '/assets/images/resources/fig-1-6.png' | relative_url }}" alt="Fig. 1.6: partition function of the 2D square lattice Ising model as a tensor network" loading="lazy"></figure>

Once the partition function is obtained, one still has to evaluate it. In 1D this is simply done by diagonalizing the Boltzmann weight (or transfer) matrix, but in 2D, the transfer matrix is of infinite size in the thermodynamic limit. How should one proceed? I mention some strategies below.

#### 2.2. Three main approaches for contracting the partition function

There are, in spirit, three main strategies to contract infinite 2D partition functions written as tensor networks:

1. **Boundary MPS approach**: Looking for the leading eigenvector from the top/bottom/left/right. This is done with iTEBD or, better, with VUMPS or iDMRG.
2. **Corner-transfer matrix**: inspired by the work of Baxter, this approach consists in looking for an environment for the central site with a fixed-point algorithm.
3. **Tensor network renormalization group**: this approach is the actual real-space renormalization group approach. The original algorithm by Levin and Nave is easy to understand and implement but it has some fundamental flaws in terms of the properties of the entanglement spectrum that it converges to. These can be fixed either by higher-order TRG approaches, or by the TNR algorithm.

Below, I list some references for these strategies.

#### 2.3. Corner transfer matrices: an origin of tensor networks

In the context of classical spin systems, tensor network techniques can be seen quite transparently as an extension of existing transfer matrix approaches, going back all the way to Kramers and Wannier's works and Onsager and Kaufmann's papers in the 1940's, followed by Fisher, Kasteleyn and Baxter's work in the 1960s and 1970s. Reading these works with the language of tensor networks in mind, one seems to spot tensor network ideas everywhere.

In particular, the corner transfer matrix renormalization group approach of Nishino and Okunishi found its origin in a re-exploration of Baxter's corner transfer matrix in the language of DMRG.

**Main Idea**: The goal here is to find a strategy to approximate well the environment of a single tensor / site using a matrix product of a few tensors.

Key papers are mentioned below, but I would like to highlight [Samuel Nyckees's PhD thesis](https://infoscience.epfl.ch/handle/20.500.14299/242151) which provides a thorough introduction as well as an extension to the honeycomb lattice.

- Baxter 1968, <https://doi.org/10.1063/1.1664623>: this is where he came up with the ideas behind both VUMPS and CTMRG.
- Baxter 1978: <https://doi.org/10.1007/BF01011693> the first tensor network equations!
- Nishino & Okunishi 1996 <https://journals.jps.jp/doi/10.1143/JPSJ.65.891> (classical)
- Orus & Vidal 2009 <https://doi.org/10.1103/PhysRevB.80.094403> (for quantum systems)

#### 2.4. Boundary MPS approaches

**Main Idea**: The goal here is to approximate the leading eigenvector of the row-to-row transfer matrix in the form of a Matrix-Product-State. Namely, we leverage all the well-controlled tools developed for the study of quantum 1D systems and apply them to infinite row-to-row transfer matrices. There are two main ways to do this, either using imaginary time-evolved block decimation or variational uniform matrix product states.

<figure><img src="{{ '/assets/images/resources/fig-1254.png' | relative_url }}" alt="Boundary MPS approach for the row-to-row transfer matrix" loading="lazy"></figure>

Variational uniform matrix product states or VUMPS:

- Zauner-Stauber, Vanderstraeten, Fishman, Verstraete, Haegeman 2018 <https://doi.org/10.1103/PhysRevB.97.045145>.
- Fishman et al. 2018, <https://doi.org/10.1103/PhysRevB.98.235148> (also for CTMRG).
- Nietner et al. 2020, <https://doi.org/10.22331/q-2020-09-21-328>
- Vanderstraeten, Haegeman, Verstraete, [SciPost Phys. Lecture Notes, (2019)](https://scipost.org/10.21468/SciPostPhysLectNotes.7) (in my opinion the best introduction to VUMPS)

iTEBD:
A direct extension of the groundbreaking work by Vidal for 1D quantum systems.
Its main quality is the easy "onboarding" if you want to start coding TNs.

- Orus, Vidal: <https://arxiv.org/abs/0711.3960>. The published version has some mistakes in the figures explaining the algorithm. The correct version is in the 2009 arXiv version (v4).

#### 2.5. Real space renormalization group using tensor networks

**Main idea**: use truncation of the tensors as a way to define a real-space renormalization group map. The original tensor renormalization group approach (TRG) has fundamental problems already highlighted by the authors in their original paper, and strategies have been devised to tackle these fundamental challenges. Nevertheless, despite its fundamental issues, TRG is perhaps the simplest tensor network algorithm one can write to study partition functions.

- TRG: M. Levin & C. Nave, [Phys Rev Lett **99**, 120601 (2007)](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.99.120601)
- Gilt-TNR: M. Hauru et al, [Phys Rev B **97**, 045111 (2018)](https://doi.org/10.1103/PhysRevB.97.045111)
- See also a number of works by T. Xiang's group.
- Obtaining a correct RG flow: See recent works by S. Rychkov, N. Ebel and T. Kennedy

## 3. Partition functions of frustrated spin systems

In the case of frustrated spin systems, simply writing the partition function using Boltzmann weights on bonds can lead to numerical instabilities.

During my PhD, we contributed to highlight this problem and suggested a solution for a family of models, namely Ising models with farther-neighbor interactions. Others have shown how to extend this to XY models. Progress is still ongoing!

- Problem: Zhu and Katzgraber, <https://arxiv.org/abs/1903.07721>
- Problem and a solution for translation invariant models: B. Vanhecke, **J. Colbois**, et al. [PhysRevResearch.3.013041 (2021)](https://doi.org/10.1103/PhysRevResearch.3.013041)
- Problem and a solution for spin glasses: Liu et al, [Phys Rev Lett. **126** 090506 (2021)](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.126.090506)
- Application: **J. Colbois**, B. Vanhecke, et al. [PhysRevB.106.174403 (2022)](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.106.174403)
- XY case: Song and Zhang, [PhysRevB **108** 224404 (2023)](https://doi.org/10.1103/PhysRevB.108.224404)
- 3D case when the ground-state rule is well known: Vanderstraeten et al, [PhysRevE **98** 042145 (2018)](https://doi.org/10.1103/PhysRevE.98.042145)

<h1 id="condensed-matter">Condensed matter</h1>

**What will you find here?**
Links to introductory material for condensed matter and useful webpages [Under construction]

## Useful links

- <https://ncatlab.org/nlab/show/HomePage> A wiki-like page with some useful definitions.
- <https://ethanlake.github.io/index.html> Ethan Lake's Physics Diaries

<h1 id="paper-complements">Paper complements</h1>

**What will you find here?**
Some results belong in a paper. Some belong in its appendices or supplemental material. And some more belong here: small comments, marginal improvements and additional results related to my publications.

## 1. Supplemental data for "Breaking the chains" - PRB 2023

<https://doi.org/10.1103/PhysRevB.108.144206>

[LocalizationLengthsAL_Lyapunov_1000Es.txt]({{ '/assets/files/LocalizationLengthsAL_Lyapunov_1000Es.txt' | relative_url }}): Localization lengths obtained as described in the appendix: average over DOS, error, max value and min value. Please cite this paper if you find this helpful.

<h1 id="behind-physics">Behind Physics</h1>

**What will you find here?**
Excellent researchers have shared the experience and insight gained from their years of research in clear and concise discussions.
Contributions welcome!

## The classics

#### About Emergence

- [More is different](http://doi.org/10.1126/science.177.4047.393), P.W. Anderson, Science **177** (4047), 393 (1972)
- [Simple Lessons from Complexity](https://doi.org/10.1126/science.284.5411.87), N. Goldenfeld and L. P. Kadanoff, Science **284** 87-89 (1999)
- [Singular Limits](https://doi.org/10.1063/1.1485555), *Physics Today* **55** (5): 10–11 (2002)
- [The rise of quantum materials](http://doi.org/10.1038/nphys3668), Editorial, Nature Phys 12, 105 (2016) - *If you know who wrote this, please contact me*

#### About The Art Of Research

- [The importance of stupidity in Scientific Research](http://doi.org/10.1242/jcs.033340), M. A. Schwartz, J. Cell Sci. **121** 1771 (2008)
- [Learning to Learn: you and your research](https://youtu.be/a1zDuOPkMSw?feature=shared), by Richard Hamming.

## Gems

- [An open letter to students of materials science and engineering](https://occamstypewriter.org/nicolaspaldin/2021/05/05/an-open-letter-to-students-of-materials-science-and-engineering/), N. Spaldin, (2021)
- [Extracting Dynamical equations from experimental Data is NP hard](http://journals.aps.org/prl/abstract/10.1103/PhysRevLett.108.120503), T. S. Cubitt, J. Eisert, and M. M. Wolf, PRL 108, 120503 (2012)

## Quotes

#### Everyone doubts

> Physics is very muddled again at the moment; it is much too hard for me anyway, and I wish I were a movie comedian or something like that and had never heard anything about physics.
>
> — Wolfgang Pauli

Letter to R. Kronig (21 May 1925). Quoted in R. Kronig, 'The Turning Point', in M. Fierz and V. F. Weisskopf (eds.), *Theoretical Physics in the Twentieth Century. A Memorial Volume to Wolfgang Pauli* (1960), as trans. in M. Klein, *Letters on Wave Mechanics*, x

#### About independence

> I would rather choose to be a plumber or a peddler in the hope to find that modest degree of independence still available under present circumstances.
>
> — Albert Einstein

Reportedly in a letter to Reporter Magazine, 1954. I could not find the original material, but many replies of different plumber associations are available on the web. One example: <https://www.ias.edu/ideas/2017/einstein-mccarthyism>

<h1 id="how-tos">"How to's"</h1>

**What will you find here?**
Links I found useful for academic life, especially as a PhD student / postdoc.

## Generic academic advice

- Youtube Channels:
  - [Grad School advice](https://www.youtube.com/@gradschooladvice9537)
  - [Life in Academia](https://www.youtube.com/@mrillig)
- Books (these will be available at the Néel Library from January 2026)
  - How to Get Your PhD, A Handbook for the Journey, Gavin Brown, ISBN 9780198866923
  - What every postdoc needs to know, Liz Elvidge, Carol Spencely, Emma Williams, ISBN 9781800615670

## Reading

Condensed matter reading

- **arXiv: condmat/new**. You can set an email alert.
- **SciRate:** arXiv, with an extra layer such that people can vote ("scite") papers up.
- **Journal Club of condensed matter**
- Specialized blogs and curated arXiv lists:
  - Tomotoshi Nishino, the DMRG webpage.
  - Antoine Tilloy's blog

Keeping track

- Of your literature: Zotero.
- Of your knowledge: Zotero / Obsidian. See for instance this Medium article by Alexandra Phelan <https://medium.com/@alexandraphelan/an-updated-academic-workflow-zotero-obsidian-cffef080addd> on how she manages her knowledge base.
- [Lab notebook](https://youtu.be/GU1DxENGrcI?si=0VocusjpJ6KO1jhp)

## Communicating

Speaking

- [How to speak](https://www.youtube.com/watch?v=Unzc731iCUY), Lecture by Patrick Winston, MIT

Writing

- Advisor's corner, which gathers [several key advice lists for writing](https://obm.physics.metu.edu.tr/advisor)
- [Letters](https://journals.aps.org/prl/edannounce/PhysRevLett.100.100001)

Figures

- [Make your plots readable](https://www.color-blindness.com/coblis-color-blindness-simulator/) for people who suffer from colorblindness

## Coding

- **Use git. You need version control.**
- Unit testing: see for instance this [blog post](https://patrickemonts.com/post/unit_test/) by Patrick Emonts.
- This [list of ideas](https://learn.vscode.one/?ref=vscode.one) on how to use VS code

## Applying

Should you do a PhD / should you do a postdoc?

- [Think carefully about following your passion](https://youtu.be/8MJh4B3bqP8?si=XBNlY8Vvc9p_d_xh) - Samuel Bosch, on choosing a career path
- [How to get a postdoc, a faculty position, & why you might or might not want one](https://www.youtube.com/watch?v=u8CJKapn6Z8&t=23s) - Darren Lipomi UCSD
- I really recommend the two books listed at the top of this page.

If you decide to apply for a Postdoc: some advice by other people

1. Ask for advice from your advisor, other PIs, PhD students who graduated, etc.
2. Postdoc is **postdoctoral training** - take this chance to learn.
3. You will also eventually be hired for your **questions**.
4. Think what people look for in a postdoc (for instance [here](https://www.youtube.com/watch?v=glRKIyIF6Ig), [here](https://www.youtube.com/watch?v=jH4wnf9ZQTA), [here](https://www.youtube.com/watch?v=ctHQ3OSAyK4), and [here](https://youtu.be/jjzL80WDan0?si=k9OU6242R6XbRXm_)) - again: ask around for advice
5. [How to write a postdoc cover letter](https://www.youtube.com/watch?v=D94ntZ5cG4A)
6. [How to prepare interview presentation](https://www.youtube.com/watch?v=jH4wnf9ZQTA)
7. **You** are **also** (but not only ;) ) interviewing the PI: [green flags](https://www.youtube.com/watch?v=jH4wnf9ZQTA), [choose a postdoc PI who acts as a mentor](https://www.youtube.com/watch?v=mdLrxAuAa1Y)

Questions section:

1. Of course, be ready to answer technical questions about your research.
2. Besides this: where are you heading?
3. What are your strong suits?
4. How do you see your integration to the lab / group?
5. As you get to more advanced postdocs: What are the most important questions in contemporary research in your field?

<h1 id="diversity">Diversity</h1>

**What will you find here?**
Some links to various initiatives and reading material related to diversity in STEM and / or academic environment

## Key links

Why we need to think about it:

- [The stereotype threat](https://en.wikipedia.org/wiki/Stereotype_threat)
- [Harvard test for implicit biases](https://implicit.harvard.edu/implicit/takeatest.html)
- [First-generation college students as academic learners: A systematic review](https://journals.sagepub.com/doi/abs/10.3102/0034654319899707) (J Ives, 2020; behind a paywall)

What we can do about it:

- [Better Allies](https://betterallies.com/), for more inclusive workplaces
- [Improving the experience](https://youtu.be/e-GKGF-zXi4?si=AGpPJjKNBlrRtah2) of first-generation academics (see also review above)
- How to write an unbiased recommendation letter [[1](https://www.feinberg.northwestern.edu/md-education/learning-environment/letters-of-recommendation.html)] [[2](https://csw.arizona.edu/sites/default/files/avoiding_gender_bias_in_letter_of_reference_writing.pdf)]
- [Make it awkward](https://www.thelipscombe.com/makeitawkward) (See also [this discussion](https://aeon.co/essays/we-should-take-awkwardness-less-personally-and-more-seriously))
- [Unblocking the leaky pipeline for black early-career academics](https://www.hepi.ac.uk/reports/unblocking-the-pipeline-supporting-the-retentionprogression-and-promotion-of-black-early-career-academics/)

## Inclusivity aspects at CNRS (in french)

- <https://carrieres.cnrs.fr/inclusion-et-handicap/> Adaptive measures for researchers with disabilities
- [CNRS plan for equality in 2024-2026](https://mpdf.cnrs.fr/wp-content/uploads/2024/02/Plan-daction-egalite-CNRS-2024-26.pdf), focusing on women at CNRS

## Gender inequality

- The [gender-equality paradox in STEM](https://en.wikipedia.org/wiki/Gender-equality_paradox) has been at least partially debunked.
- [An extensive study](https://www.nature.com/articles/s41586-025-09126-4) (behind a paywall :( ) on all french students during 4 years (including Covid) and showing that the gender differences in maths arise *in the first few months* of mandatory school, when comparing students who have the same level in maths upon entering mandatory school.

## Sexism and harassment

- [This video](https://www.youtube.com/watch?v=8DNRBa39Iig&list=PLlKeLhFiZ6haoBXoG5kaenguPqNCOpzLC&index=2) by A. Collier
- I believe that in the beginning she refers to [this paper](https://doi.org/10.1103/PhysRevPhysEducRes.15.010121). There are some issues with how the results are presented (google it), but I do encourage you to look at the data in Table IV (Appendix B).

<h1 id="grenoble">Grenoble</h1>

**What will you find here?**
Grenoble has an extremely rich scientific environment, in particular in physics. A few links below give a glimpse of it.

## Institut Néel

- [Theory of Condensed Matter (TMC) team](https://neel.cnrs.fr/equipes-poles-et-services/theorie-de-la-matiere-condensee-tmc) at [Institut Néel](https://neel.cnrs.fr/)
- [CNRS](https://www.cnrs.fr/en) \| [Université Grenoble Alpes](https://www.univ-grenoble-alpes.fr/) \| [Grenoble INP](https://www.grenoble-inp.fr/)

## Seminars

- [List of seminars at institut Néel](https://neel.cnrs.fr/en/all-events-from-institut-neel) (including Néel seminars, Quantum Materials, NEQ, etc.)
- The [theory seminars](https://lpmmc.cnrs.fr/spip.php?article168&lang=fr) (Past speakers since I contribute to its organization: [2025]({{ '/assets/files/TheorySeminars_2025_list.pdf' | relative_url }}))
- The [QuantAlps colloquia](https://quantalps.univ-grenoble-alpes.fr/events-opportunities/events/colloquia/quantalps-colloquia-1312410.kjsp)

## Scientific neighborhood

This list is far from exhaustive, and mostly based on the connection with condensed matter theory.

On campus:

- [Laboratoire de Physique et Modélisation des Milieux Condensés (LPMMC)](https://lpmmc.cnrs.fr/)
- [Laboratoire National des Champs Magnétiques Intenses (LNCMI)](https://lncmi.cnrs.fr/)
- [G2Elab](https://g2elab.grenoble-inp.fr/)

Nearby:

- [CEA Grenoble - IRIG](https://irig.cea.fr/drf/irig)
- [Institut Laue-Langevin](https://www.ill.eu/fr/)
- [European Synchrotron Radiation Facility (ESRF)](https://www.esrf.fr/)
- [Laboratoire Interdisciplinaire de Physique (LiPhy)](https://liphy.univ-grenoble-alpes.fr/fr/accueil)
- [Institut Fourier](https://www-fourier.univ-grenoble-alpes.fr/fr)

## Common organizations

- [SFP](https://www.sfphysique.fr/section-locale/alpes/) (French physics society)
- [QuantAlps](https://quantalps.univ-grenoble-alpes.fr/)
- Labex MateriAlps (website in construction)
- [GIANT](https://www.giant-grenoble.org/)
- Mailing lists registration:
  - <https://listes.grenoble.cnrs.fr/sympa/lists>
  - <https://listes.univ-grenoble-alpes.fr/sympa/lists>
  - <https://sympa.inria.fr/sympa/lists>

<h1 id="fun">Fun</h1>

**What will you find here?**
Scientifically accurate & non-scientifically accurate distractions!

## Books

Main message: Conan Doyle wrote SF and Asimov wrote mysteries

***Sci-Fi***

- Greg Egan: Diaspora (novel), Axiomatic (short stories)
- Cixin Liu: The Wandering Earth, Ball Lightning, Remembrance of Earth's past (aka Three Body problem trilogy),...
- Andreas Eschbach: The Carpet Makers, The Last of his Kind, Lord of All Things, Aquamarin, Solarstation,...
- Isaac Asimov: Foundation cycle, Robots cycle
- Frank Herbert: Dune cycle
- Arthur Conan Doyle: Professor Challenger series
- Edwin Abbott: Flatland

***Mystery / investigation***

- Arthur Conan Doyle
- Isaac Asimov: "Black Widowers" series

***French books***

*French Sci-Fi / uchrony*

- Jules Verne (of course): 20'000 lieues sous les mers, Le Tour du Monde en 80 jours, ...
- Julia Verlanger: the full collection
- Robert Merle: Malevil, Un animal doué de raison, La mort est mon métier, Les hommes protégés, ...
- Pierre Bordage: Wang cycle

*French "polars"*

- Fred Vargas: Un peu plus loin sur la droite, Sans feu ni lieu, Pars vite et reviens tard, L'homme aux cercles bleus, L'homme à l'envers, Sous les vents de Neptune, Quand sort la recluse,...

## Quotes and internet bookmarks

#### Behind... music

> He [Gwilym Simcock] said "when you have technique, then your technique will give your ears ideas". And I had always thought that your ears dictated everything, that was my experience. What I didn't realize is that if you give yourself a capacity that's greater than your ears, then your ears just sponge up all the technique and grow as well.
>
> — Jacob Collier [Musician]

Jacob Collier says this in his interview here: <https://youtu.be/ERvd5QjupSU?si=SfvsKZpqHkgChBu6&t=1680>.
