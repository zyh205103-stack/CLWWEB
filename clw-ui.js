(() => {
  const dictionary = window.clwText
  const languages = ['zh', 'en', 'fr']
  const label = document.querySelector('.lang')
  const switcher = document.createElement('div')
  switcher.className = 'languages'
  if (label) label.replaceWith(switcher)
  else document.querySelector('header').append(switcher)

  const changes = []
  function register(original, set) {
    const key = original.trim().replace(/\s+/g, ' ')
    if (!Object.hasOwn(dictionary, key)) return
    const values = [original, ...dictionary[key].map(value => original.replace(original.trim(), value))]
    changes.push(index => set(values[index]))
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
  const sheet = document.createElement('dialog')
  sheet.className = 'profile-sheet'
  sheet.innerHTML = '<button type="button">×</button><h2 id="profile-title"></h2><p></p>'
  sheet.setAttribute('aria-labelledby','profile-title')
  document.body.append(sheet)
  sheet.onclick = e => {
    if (e.target === sheet || e.target.closest('button')) sheet.close()
  }
  document.querySelectorAll('.staff-bio').forEach(bio => {
    const card = bio.closest('figure')
    const button = document.createElement('button')
    button.className = 'open-profile'
    button.textContent = '+'
    button.setAttribute('aria-haspopup','dialog')
    button.setAttribute('aria-label',bio.parentElement.firstChild.textContent.trim())
    button.onclick = () => {
      sheet.querySelector('h2').textContent = button.getAttribute('aria-label') + ' ' + card.querySelector('.staff-role').textContent
      sheet.querySelector('p').textContent = bio.textContent
      sheet.showModal()
    }
    card.append(button)
  })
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
    sheet.querySelector('button').setAttribute('aria-label',['关闭','Close','Fermer'][index])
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
  if (new URLSearchParams(location.search).get('review') === '1') {
    for (const link of links) {
      const url = new URL(link.href)
      url.searchParams.set('review','1')
      link.href = url.href
    }
    const style = document.createElement('link')
    style.rel = 'stylesheet'
    style.href = 'review.css'
    document.head.append(style)
    const script = document.createElement('script')
    script.src = 'review.js'
    document.head.append(script)
  }
  let preferred = new URLSearchParams(location.search).get('lang')
  try { preferred ||= localStorage.getItem('clw-language') } catch {}
  apply(languages.includes(preferred) ? preferred : 'zh')
})()
