from __future__ import annotations

import html


def railings_page(*, item, hero, page, section_heading, service_card, PHONE_LINK, PHONE_DISPLAY):
    """A focused service page using the established site layout and real project photos."""
    materials = [
        ("Aluminum", "Clean lines and finish options to coordinate with your porch, steps or deck."),
        ("Steel", "A distinctive look for stair and landing railings, with styles that suit modern or traditional homes."),
        ("Vinyl", "A clean, consistent finish for exterior spaces, with the right posts and supports for the system."),
        ("Wood", "Natural character, with paint or stain options to suit your stairs, porch or deck."),
    ]
    material_cards = "".join(
        f'<article class="railing-material reveal"><h3>{name}</h3><p>{description}</p></article>'
        for name, description in materials
    )
    faqs = "".join(
        f'<details class="reveal"><summary>{html.escape(question)}</summary><p>{answer}</p></details>'
        for question, answer in item["faq"]
    )
    related = "".join(service_card(slug, compact=True) for slug in item["related"])
    body = f"""
    {hero(item['hero'], item['hero_alt'], 'Railings · London &amp; St. Thomas', item['name'], item['lead'], small=True, position='50% 42%', mobile_position='50% 42%', secondary=('#railing-projects', 'See our railing work'), story_banner=True)}
    <main id="main">
      <section class="section section-paper">
        <div class="wrap">
          <nav class="railing-breadcrumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><a href="/services/">Services</a><span aria-hidden="true">/</span><span aria-current="page">Railings</span></nav>
          <div class="service-intro">
            <div class="reveal"><p class="eyebrow">Inside and outside your home</p><h2>A railing that belongs.<br>A hand where you need it.</h2><p>Whether you want a fresh look for the front porch, a railing along an open staircase or a more secure handhold on the steps, we can help. We install, replace and repair railings, with attention to the existing structure and the way you use the space.</p><p>Rene and Steph work with you to choose the material, style and scope that make sense for your home.</p><a class="text-link dark-link" href="/contact/#quote">Tell us about your railings</a></div>
            <ul class="scope-list reveal"><li>Interior stair railings and banisters</li><li>Porch, deck and exterior step railings</li><li>Wall-mounted handrails</li><li>Landing and open-edge guards</li><li>Loose or worn railing repairs</li><li>Replacement posts, pickets and sections</li></ul>
          </div>
        </div>
      </section>
      <section class="section section-charcoal" id="railing-materials">
        <div class="wrap">
          {section_heading('Choose the right fit', 'Aluminum, steel, vinyl or wood', 'The best choice depends on the location, the look you want and the upkeep you have in mind. We help you choose a suitable railing system and finish for your project.')}
          <div class="railing-material-grid">{material_cards}</div>
        </div>
      </section>
      <section class="section section-paper" id="railing-projects">
        <div class="wrap">
          {section_heading('Our railing work', 'See the difference a railing can make', 'Two projects showing the change from the existing porch and staircase to the new railings.')}
          <article class="railing-project reveal">
            <div class="railing-project-heading"><h3>A new look for the front porch</h3><p>Brown railings and matching square columns replace the older cream railings and give the front porch a more coordinated finish.</p></div>
            <div class="railing-photo-pair railing-porch-pair">
              <figure><img src="/railing-porch-before.jpg" alt="Older cream porch railings and turned columns before replacement" loading="lazy"><figcaption>Before</figcaption></figure>
              <figure><img src="/railing-porch-after.jpg" alt="Brown porch railings and matching square columns after installation" loading="lazy"><figcaption>New porch railings</figcaption></figure>
            </div>
          </article>
          <article class="railing-project reveal">
            <div class="railing-project-heading"><h3>Adding a railing along an open staircase</h3><p>A black railing now follows the open side of the stairs, while the wooden wall handrail remains. These photos show the railing installation during a larger renovation.</p></div>
            <div class="railing-photo-pair railing-stair-pair">
              <figure><img src="/railing-interior-before.jpg" alt="Interior stairs with a wooden wall handrail before a railing was added along the open side" loading="lazy"><figcaption>Before the stair railing</figcaption></figure>
              <figure><img src="/railing-interior-installed.jpg" alt="Black railing installed along an interior staircase during a wider renovation" loading="lazy"><figcaption>Railing installed · renovation in progress</figcaption></figure>
            </div>
          </article>
        </div>
      </section>
      <section class="section section-charcoal" id="railing-safety">
        <div class="wrap railing-safety-grid">
          <div class="editorial-copy reveal"><p class="eyebrow">Safety in everyday use</p><h2>Support where you need it</h2><p>A handrail gives you something to hold as you use the stairs. A guard helps protect an open side or landing. Depending on the space, both may be needed.</p><p>We look at the posts, connections and mounting surfaces as well as the railing itself. A loose railing, damaged section or missing handhold is a good reason to have the setup reviewed.</p><ul class="railing-safety-list"><li><strong>A comfortable handhold</strong><span>Handrails that suit the stair layout and are easy to reach and grasp.</span></li><li><strong>Secure connections</strong><span>Posts, brackets and fasteners considered together with the surface they attach to.</span></li><li><strong>The right system for the space</strong><span>Material selection, spacing, height and local requirements reviewed for the project.</span></li></ul><p class="railing-source-link"><a href="https://london.ca/living-london/building-renovating/building-permits/you-apply-building-permit" target="_blank" rel="noopener noreferrer">City of London building-permit information</a></p></div>
          <figure class="railing-detail reveal"><img src="/railing-landing-detail.jpg" alt="Black stair railing continuing around an upper landing during renovation" loading="lazy"><figcaption><strong>Stair and landing detail</strong><span>The railing continues around the open landing. Flooring work is still in progress.</span></figcaption></figure>
        </div>
      </section>
      <section class="section section-paper">
        <div class="wrap faq-layout"><div class="reveal"><p class="eyebrow">A few helpful answers</p><h2>Planning your railing project</h2><p>Tell us what you would like to change. Photos can follow when we reply.</p></div><div class="faq-list">{faqs}</div></div>
      </section>
      <section class="section section-charcoal">
        <div class="wrap">{section_heading('Related services', 'Have a few other repairs in mind?', 'Railing work can be discussed alongside deck repairs, stairs, trim and other improvements.')}<div class="service-grid related-grid">{related}</div></div>
      </section>
      <section class="cta-section"><div class="wrap cta-panel reveal"><div><p class="eyebrow">Based in Westmount · Serving London &amp; St. Thomas</p><h2>Let us take a look at your railings</h2><p>Tell us whether the work is inside or outside, what you want to improve and any material or colour preferences. We will help you work through the next steps.</p></div><div><a class="button button-primary" href="/contact/#quote">Request a railing quote</a><span><a class="cta-phone" href="tel:{PHONE_LINK}">Call {PHONE_DISPLAY}</a><span aria-hidden="true"> · </span><a class="cta-phone" href="sms:{PHONE_LINK}">Text us</a></span></div></div></section>
    </main>"""
    document = page(item["title"], item["description"], "/services/railings/", item["hero"], "services", body, "service-page railings-page", image_alt=item["hero_alt"])
    return document.replace('</head>', '<link rel="stylesheet" href="/railings.css?v=20261203-1">\n    </head>')
