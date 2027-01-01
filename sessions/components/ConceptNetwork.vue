<script setup>
defineProps({ topic: String, step: Number })

const lookup = [
  'A browser or mobile app sends a request. The server responds.',
  'An IP (Internet Protocol) address identifies the destination on the network.',
  'DNS (Domain Name System) maps a domain name to an IP address.',
  'The browser checks its local cache first.',
  'On a miss, the browser asks a DNS resolver.',
  'If needed, the resolver follows referrals to the authoritative server.',
  'The resolver caches the result and returns the IP address.',
  'The client can now connect directly to the server.',
]
const tls = [
  'HTTPS protects HTTP requests and responses in transit.',
  'The client starts the TLS handshake.',
  'The server replies with its certificate.',
  'The client verifies the certificate. Both sides derive session keys.',
  'The handshake adds some overhead. The HTTP request is encrypted.',
  'The server’s response travels over the same protected connection.',
]
const paths = [
  ['Client hello', false], ['Server hello and certificate', true],
  ['Encrypted HTTP request', false], ['Encrypted HTTP response', true],
]
const delays = [
  ['Distance', 'Travel between regions'],
  ['Serialization', 'Converting the data'],
  ['Processing', 'Work on the server'],
  ['Queueing', 'Waiting when busy'],
]
</script>

<template>
  <div v-if="topic === 'dns'" class="scene">
    <div class="explain">Client–server model <span class="note">· Example lookup for example.com</span></div>
    <svg viewBox="0 0 880 188" role="img" :aria-label="lookup[step]">
      <ScGlyph kind="user" :x="69" :y="123" label="Client" :label-size="21" />
      <ScGlyph kind="app" :x="795" :y="123" label="Server" :label-size="21" />
      <text v-if="step >= 1" x="795" y="84" class="ip">93.184.216.34</text>
      <g v-if="step >= 2" class="pop">
        <rect x="255" y="3" width="182" height="58" rx="10" fill="#182c40" stroke="#f4c14a" stroke-width="2" />
        <text x="346" y="39">DNS resolver</text>
      </g>
      <g v-if="step === 3" class="pop">
        <text x="93" y="39">Local cache</text>
        <path d="M69 52 V87" stroke="#fb7185" stroke-width="3" />
      </g>
      <g v-if="step >= 4 && step <= 6">
        <PhotoFlow v-if="step !== 5" :key="step" :phase="0" :hops="1" :reverse="step === 6"
          :points="[[94,98],[183,32],[248,32]]" color="#f4c14a" />
        <text x="343" y="91" class="ip">{{ step === 6 ? '93.184.216.34' : 'example.com' }}</text>
      </g>
      <g v-if="step === 5" class="pop">
        <path d="M437 32 H474" stroke="#f4c14a" stroke-width="2" />
        <text x="642" y="25">1. Root · 2. Top-level domain (TLD)</text>
        <text x="625" y="51">3. Authoritative server</text>
      </g>
      <g v-if="step === 0 || step === 7">
        <PhotoFlow :phase="0" :hops="2" :points="[[104,111],[760,111]]" color="#7dd3fc" />
        <PhotoFlow :phase="1" :hops="2" :points="[[760,138],[104,138]]" color="#5eead4" />
        <text x="432" y="100" fill="#7dd3fc">Request</text>
        <text x="432" y="167" fill="#5eead4">Response</text>
      </g>
    </svg>
    <div class="cue"><span :key="step" class="pop">{{ lookup[step] }}</span></div>
  </div>

  <div v-else-if="topic === 'proxies'" class="scene">
    <div class="pair">
      <div v-for="(proxy, i) in ['Forward proxy', 'Reverse proxy']" :key="proxy"
        :class="step === 2 || step === i ? 'active' : 'soft'">
        <strong>{{ proxy }}</strong>
        <div>{{ i ? 'Hides the servers from the client' : 'Hides the client from the server' }}</div>
        <svg viewBox="0 0 410 105">
          <ScGlyph kind="user" :x="41" :y="38" label="Client" :label-size="19" />
          <ScGlyph kind="lb" :x="i ? 241 : 169" :y="38" label="Proxy" :label-size="19" />
          <ScGlyph kind="app" :x="369" :y="38" :label="i ? 'Servers' : 'Server'" :label-size="19" />
          <PhotoFlow :points="[[76,38],[i ? 206 : 134,38]]" :phase="step === i ? 0 : -1" :hops="2" color="#7dd3fc" />
          <PhotoFlow :points="[[i ? 276 : 204,38],[334,38]]" :phase="step === i ? 1 : -1" :hops="2" color="#5eead4" />
        </svg>
        <div class="note">{{ i ? 'Routing, SSL termination, caching, compression and load balancing' : 'Privacy and content filtering' }}</div>
      </div>
    </div>
    <div class="cue">{{ ['The proxy acts for the client.', 'The proxy acts for the servers.', 'The request takes an extra hop in both cases.'][step] }}</div>
  </div>

  <div v-else-if="topic === 'latency'" class="scene">
    <div class="explain"><strong>Latency</strong> is the time from request to response.</div>
    <svg viewBox="0 0 880 85">
      <ScGlyph kind="user" :x="50" :y="42" />
      <ScGlyph kind="app" :x="830" :y="42" />
      <PhotoFlow :phase="0" :hops="2" :points="[[86,29],[794,29]]" color="#7dd3fc" />
      <PhotoFlow :phase="1" :hops="2" :points="[[794,56],[86,56]]" color="#5eead4" />
      <text x="440" y="19" fill="#7dd3fc">Request</text>
      <text x="440" y="80" fill="#5eead4">Response</text>
    </svg>
    <div class="delays">
      <div v-for="([name, detail], i) in delays" :key="name" :class="{ soft: step > 0 && step < 5 && step !== i+1 }">
        <strong :class="{ selected: step === i+1 }">{{ name }}</strong><div class="note">{{ detail }}</div>
      </div>
    </div>
    <div class="cue">{{ step < 5 ? 'Every hop and processing step adds to the user’s wait.' : 'A CDN, caching or a closer service region can reduce the wait.' }}</div>
  </div>

  <div v-else-if="topic === 'http'" class="scene">
    <div class="explain"><strong>HTTP</strong> · Hypertext Transfer Protocol</div>
    <div v-for="([term, value], i) in [
      ['Request and response', 'HTTP/1.1 uses text for methods, headers and status lines.'],
      ['Stateless by default', 'Each request stands on its own.'],
      ['Remembering state', 'Cookies, tokens or sessions'],
      ['Request methods', 'GET    POST    PUT    DELETE'],
      ['Response status', '200 OK    404 Not Found    500 Server Error'],
    ]" :key="term" class="http" :class="{ soft: i !== step }">
      <strong>{{ term }}</strong><span :class="{ mono: i > 2 }">{{ value }}</span>
    </div>
  </div>

  <div v-else class="scene">
    <div class="explain"><strong>HTTPS</strong> is HTTP over TLS (Transport Layer Security).</div>
    <svg viewBox="0 0 880 196" role="img" :aria-label="tls[step]">
      <ScGlyph kind="user" :x="60" :y="92" label="Client" :label-size="20" />
      <ScGlyph kind="app" :x="820" :y="92" label="Server" :label-size="20" />
      <path d="M120 4 V192 M760 4 V192" stroke="#51677f" stroke-width="2" />
      <g v-for="([title, reverse], i) in paths" :key="title">
        <g v-if="step >= (i < 2 ? i+1 : i+2)" :transform="'translate(0 '+(34 + i*51)+')'"
          :class="{ soft: step !== (i < 2 ? i+1 : i+2) }">
          <text x="440" y="-10" :fill="i < 2 ? '#f4c14a' : '#5eead4'">{{ title }}</text>
          <PhotoFlow v-if="step === (i < 2 ? i+1 : i+2)" :points="[[123,0],[757,0]]" :reverse="reverse" :phase="0" :hops="1" :color="i < 2 ? '#f4c14a' : '#5eead4'" />
          <ScArrow v-else :x1="reverse ? 757 : 123" :x2="reverse ? 123 : 757" :y1="0" :y2="0" :color="i < 2 ? '#f4c14a' : '#5eead4'" />
        </g>
      </g>
      <text v-if="step === 0" x="440" y="102">TLS handshake before application data</text>
    </svg>
    <div class="cue">{{ tls[step] }}</div>
  </div>
</template>

<style scoped>
text { text-anchor: middle; font-size: 20px; font-weight: 500 }
text:not([fill]) { fill: #eaf0f8 }
text.ip { fill: #f4c14a; font-size: 19px }
.delays { display: grid; grid-template-columns: repeat(4, 1fr); text-align: center }
.delays .note { font-size: 19px; margin-top: 6px }
.selected { border-bottom: 3px solid }
.http { display: grid; grid-template-columns: 280px 1fr; align-items: center; font-size: 23px }
.http strong { border-left: 4px solid; padding-left: 12px }
.http.soft strong { border-color: transparent }
.soft, strong { transition: opacity .3s, border-color .3s }
</style>
