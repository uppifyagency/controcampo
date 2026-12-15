// Native scroll, sticky stage. Supply a paused GSAP timeline with normalized stops.
window.controcampoChapters = function (root, stops, compose) {
  const panel = root.querySelector('[data-stage]')
  const buttons = [...root.querySelectorAll('[data-stop]')]
  if (!panel || stops.length < 2 || stops.length !== buttons.length ||
      stops[0] !== 0 || stops.at(-1) !== 1 ||
      stops.some((v,i) => !Number.isFinite(v) || (i && v <= stops[i-1])))
    throw new Error('Invalid chapter stops')
  if (!window.gsap || !window.ScrollTrigger) return () => {}
  const mm = gsap.matchMedia()
  mm.add('(prefers-reduced-motion: no-preference) and (min-height: 520px)', () => {
    root.classList.add('is-story')
    const timeline = gsap.timeline({paused:true, defaults:{ease:'none'}})
    compose(timeline, panel)
    let active = -1
    function update(progress) {
      const index = stops.reduce((best,t,i) =>
        Math.abs(t-progress) < Math.abs(stops[best]-progress) ? i : best, 0)
      if (active === index) return
      active = index
      root.dataset.chapter = String(index)
      buttons.forEach((b,i) => b.setAttribute('aria-current', i === index ? 'step' : 'false'))
    }
    const trigger = ScrollTrigger.create({
      trigger:root, start:'top top', end:'bottom bottom', scrub:true,
      animation:timeline, invalidateOnRefresh:true, onUpdate:self => update(self.progress)
    })
    update(trigger.progress)
    function seek(event) {
      const i = buttons.indexOf(event.currentTarget)
      window.scrollTo({top:trigger.start + stops[i]*(trigger.end-trigger.start), behavior:'smooth'})
    }
    buttons.forEach(b => b.addEventListener('click',seek))
    return () => {
      buttons.forEach(b => {b.removeEventListener('click',seek); b.removeAttribute('aria-current')})
      root.classList.remove('is-story')
      delete root.dataset.chapter
    }
  })
  return () => mm.revert()
}
