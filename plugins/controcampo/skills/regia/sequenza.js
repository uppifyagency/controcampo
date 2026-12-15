// Attach a discrete GSAP timeline. Keep a working poster without JS or GSAP.
window.controcampo = function (section, image, base, times, change = () => {}) {
  const match = gsap.matchMedia();
  const url = i => base + String(i).padStart(4, '0') + '.png';
  gsap.registerPlugin(ScrollTrigger);
  match.add('(prefers-reduced-motion: no-preference)', () => {
    let desired = -1;
    const cache = new Map();
    function load(i) {
      if (cache.has(i)) return cache.get(i);
      const frame = new Image();
      frame.src = url(i);
      const ready = frame.decode().then(() => frame).catch(() => null);
      cache.set(i, ready);
      return ready;
    }
    function render(progress) {
      let i = 0;
      while (i + 1 < times.length && progress >= (times[i] + times[i+1])/2) i++;
      if (i === desired) return;
      desired = i;
      for (const k of cache.keys()) if (Math.abs(k-i)>1) cache.delete(k);
      load(i).then(frame => {
        if (desired !== i || !frame) return;
        image.src = frame.src;
        change(i);
      });
      if (i > 0) load(i-1);
      if (i + 1 < times.length) load(i+1);
    }
    const playhead = {progress:0};
    gsap.to(playhead,{progress:1, ease:'none', onUpdate:()=>render(playhead.progress),
      scrollTrigger:{trigger:section,start:'top top',end:'bottom bottom',scrub:true}});
    render(playhead.progress);
    return () => { desired=-1; cache.clear(); image.src=url(0); change(0); };
  });
  return () => match.revert();
};
