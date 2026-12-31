(() => {
  const dictionary = window.clwText
  const languages = ['zh', 'en', 'fr']
  const label = document.querySelector('.lang')
  const switcher = document.createElement('div')
  switcher.className = 'languages'
  if (label) label.replaceWith(switcher)
  else document.querySelector('header').append(switcher)

  const changes = []
  const together = text => text.replace(/6\s座城市|Sabre Paris|La Galine|Roger Orfèvre|Cuivres de France|Tissage Moutet|FILT 1860|LE PARFAIT|Studio M\b/gi, name => name.replace(/ /g,'\u00a0'))
  function register(original, set) {
    const key = original.trim().replace(/\s+/g, ' ')
    if (!Object.hasOwn(dictionary, key)) return set(together(original))
    const values = [original, ...dictionary[key].map(value => original.replace(original.trim(), value))]
    changes.push(index => set(together(values[index])))
  }
  const walker = document.createTreeWalker(document.documentElement, NodeFilter.SHOW_TEXT)
  while (walker.nextNode()) {
    const node = walker.currentNode
    if (!node.parentElement.closest('script,style,textarea')) register(node.data, value => node.data = value)
  }
  for (const attr of ['aria-label', 'alt', 'placeholder']) {
    document.querySelectorAll('[' + attr + ']').forEach(el => {
      register(el.getAttribute(attr), value => el.setAttribute(attr, value))
    })
  }
  const menu = document.querySelector('.mnav')
  document.addEventListener('click', e => {
    if (menu && !e.target.closest('.mnav summary')) menu.open = false
  })
  document.addEventListener('keydown', e => {
    if (menu?.open && e.key === 'Escape') {
      menu.open = false
      menu.querySelector('summary').focus()
    }
  })
  const back = document.createElement('button')
  back.className = 'section-back'
  back.hidden = true
  document.body.append(back)
  let origin
  document.addEventListener('click', event => {
    const link = event.target.closest('header a[href="#brands"],header a[href="#services"]')
    if (!link || event.ctrlKey || event.metaKey || event.shiftKey || event.defaultPrevented) return
    origin = { y: scrollY, hash: location.hash, target: link.hash, link }
    back.hidden = false
  })
  back.onclick = () => {
    back.hidden = true
    const url = new URL(location.href)
    url.hash = origin.hash
    history.replaceState(history.state, '', url)
    origin.link.focus({preventScroll:true})
    window.scrollTo({top:origin.y,behavior:'instant'})
  }
  window.addEventListener('popstate', () => { if (location.hash !== origin?.target) back.hidden = true })
  const strip = document.querySelector('.retail-preview img:last-child')
  if (strip) {
    const rail = document.createElement('span')
    rail.className = 'product-rail'
    strip.before(rail)
    rail.append(strip)
  }
  const links = [...document.querySelectorAll('a[href]')].filter(link =>
    /^[.\/\w-]+\.html(?:[?#]|$)/.test(link.getAttribute('href')))
  function apply(lang) {
    const index = languages.indexOf(lang)
    document.documentElement.lang = index ? lang : 'zh-CN'
    changes.forEach(change => change(index))
    back.textContent = '↩ ' + ['返回原处','Go back','Retour'][index]
    for (const button of switcher.children) button.setAttribute('aria-pressed',button.lang === lang)
    for (const link of links) {
      const url = new URL(link.href)
      url.searchParams.set('lang',lang)
      link.href = url.href
    }
    try { localStorage.setItem('clw-language',lang) } catch {}
  }
  languages.forEach((lang,i) => {
    const button = document.createElement('button')
    button.lang = lang
    button.textContent = ['中','EN','FR'][i]
    button.setAttribute('aria-label',['中文','English','Français'][i])
    button.onclick = () => {
      apply(lang)
      const url = new URL(location.href)
      url.searchParams.set('lang',lang)
      try { history.replaceState(null,'',url) } catch {}
    }
    switcher.append(button)
  })
  if (!location.pathname.endsWith('/404.html')) {
    const style = document.createElement('link')
    style.rel = 'stylesheet'
    style.href = 'review.css?v=3'
    document.head.append(style)
    const script = document.createElement('script')
    script.src = 'review.js?v=4'
    document.head.append(script)
  }
  let preferred = new URLSearchParams(location.search).get('lang')
  try { preferred ||= localStorage.getItem('clw-language') } catch {}
  apply(languages.includes(preferred) ? preferred : 'zh')
})()
