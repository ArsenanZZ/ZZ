const {test} = require('node:test')
const assert = require('node:assert/strict')
const {readFileSync} = require('node:fs')
const {resolve} = require('node:path')
const {runInNewContext} = require('node:vm')

const script = name => readFileSync(resolve(__dirname, '../../../journal/js', name), 'utf8')
const site = 'https://zhennanzhang.com'
const service = 'https://stats.zhennanzhang.com'
const slug = 'chicago-marathon'
const tick = () => new Promise(resolve => setImmediate(resolve))

function visit({configured=service, visible=true, session=new Map(), source=site, privacy=false}={}) {
  const calls = []
  const document = {
    visibilityState: visible ? 'visible' : 'hidden',
    referrer: '',
    addEventListener() {},
    createElement() { throw new Error('Unexpected analytics frame or privacy dialog') }
  }
  const env = {
    document, ROOT: site, tr: en=>en, ext: (href,label)=>label+' '+href, ico: ()=>'', location: new URL(source), URLSearchParams, AbortSignal,
    sessionStorage: {getItem: key => session.get(key), setItem: (key,val) => session.set(key,val)},
    localStorage: {getItem: () => JSON.stringify({value:'no',expiresAt:Date.now()+1000000})},
    navigator: {userAgent: 'Firefox', globalPrivacyControl:privacy},
    A: [{series:'Run50',t:['Chicago','芝加哥']}], data: {readership:{}}, route:'story',
    setTimeout() {}, clearTimeout() {},
    async fetch(url,options) {
      calls.push({url, options})
      if(url==='/journal/geo-config.json') return {ok:true,json:async()=>({endpoint:configured})}
      if(url.startsWith('https://firestore.googleapis.com/')) return new Promise(()=>{})
      if(url===service+'/read') throw new Error('Simulated lost response')
      throw new Error('Unexpected URL')
    }
  }
  env.window = {addEventListener() {}, ZZPaths:{'en/story/0':'/run50/'+slug+'/', 'zh/story/0':'/zh/run50/'+slug+'/'}}
  env.window.top = env.window
  const api = runInNewContext(script('geo-reads.js')+'\n'+script('reading.js')+'\n;({journalAnalytics, journalGeoReport})', env)
  return {...api,document,calls}
}
const posts = browser => browser.calls.filter(c=>c.url===service+'/read')

test('count visible readers who decline analytics even with Firestore offline, once per tab/story/language',async()=>{
  const session = new Map()
  const browser = visit({session,privacy:true})
  browser.journalAnalytics.open(0,'zh')
  browser.journalAnalytics.open(0,'zh')
  await tick()
  browser.journalAnalytics.open(0,'zh')
  browser.journalAnalytics.open(0,'en')
  await tick()
  assert.equal(posts(browser).length,2)
  for(const {options} of posts(browser)){
    assert.equal(options.body,slug)
    assert.equal(options.method,'POST')
    assert.equal(options.referrerPolicy,'no-referrer')
    assert.equal(options.credentials,'omit')
    assert.equal(options.redirect,'error')
  }
  assert.equal(browser.calls.filter(c=>c.url==='/journal/geo-config.json').length,1)
  const reload = visit({session})
  reload.journalAnalytics.open(0,'zh')
  await tick()
  assert.equal(posts(reload).length,0)
})

test('disabled or unrecognized endpoints never receive reader traffic',async()=>{
  for(const configured of ['', 'http://stats.zhennanzhang.com', 'https://example.com', service+'/extra']){
    const browser = visit({configured})
    browser.journalAnalytics.open(0,'zh')
    await tick()
    assert.deepEqual(browser.calls.filter(c=>!c.url.includes('firestore.googleapis.com/')).map(c=>c.url),['/journal/geo-config.json'])
  }
})

test('hidden articles, articles closed before configuration loads, and previews send no location request',async()=>{
  const hidden = visit({visible:false})
  hidden.journalAnalytics.open(0,'zh')
  assert.equal(hidden.calls.length,0)
  const closed = visit()
  closed.journalAnalytics.open(0,'en')
  closed.journalAnalytics.reset()
  const preview = visit({source:'http://localhost:8000'})
  preview.journalAnalytics.open(0,'en')
  await tick()
  assert.equal(posts(closed).length,0)
  assert.equal(preview.calls.length,0)
})

test('owner disclosure makes no public report request',async()=>{
  for(const configured of ['',service]){
    const browser = visit({configured})
    const container = {isConnected:true,innerHTML:''}
    await browser.journalGeoReport.mountCurrent(container)
    if(configured) assert.match(container.innerHTML,/IP Geolocation by DB-IP/)
    else assert.equal(container.innerHTML,'')
    assert.deepEqual(browser.calls.map(c=>c.url),['/journal/geo-config.json'])
  }
})
