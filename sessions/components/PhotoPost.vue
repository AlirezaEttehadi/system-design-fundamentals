<script setup>
import { useId } from 'vue'
defineProps({ liked: Boolean, prints: Boolean })
const id = useId()
</script>

<template>
  <div class="post" :class="{ prints }">
    <svg viewBox="0 0 320 344" role="img" aria-label="A mountain sunset in the photo feed">
      <defs>
        <linearGradient :id="id + 'sky'" x2="0" y2="1">
          <stop stop-color="#4552a3" />
          <stop offset=".35" stop-color="#d97d92" />
          <stop offset=".65" stop-color="#ffbc72" />
          <stop offset="1" stop-color="#ffdc99" />
        </linearGradient>
        <linearGradient :id="id + 'lake'" x2="0" y2="1">
          <stop stop-color="#ffe2a1" />
          <stop offset=".36" stop-color="#e38d8d" />
          <stop offset="1" stop-color="#575395" />
        </linearGradient>
        <clipPath :id="id + 'crop'"><rect x="12" y="12" width="296" height="266" rx="14" /></clipPath>
        <path :id="id + 'pine'" d="M0 -46L-6 -26L-3 -28L-9 -13L-5 -15L-12 0H12L5 -15L9 -13L3 -28L6 -26Z" />
      </defs>
      <rect x="1" y="1" width="318" height="342" rx="24" fill="#16293f" stroke="#516983" stroke-width="2" />
      <g :clip-path="'url(#' + id + 'crop)'">
        <path d="M0 0H320V215H0Z" :fill="'url(#' + id + 'sky)'" />
        <circle cx="200" cy="113" r="52" fill="#ffda91" opacity=".17" />
        <circle cx="200" cy="113" r="41" fill="#ffda91" opacity=".25" />
        <circle cx="200" cy="113" r="32" fill="#fff1b7" />
        <path d="M22 84h54m-22 -8h53m156 17h36M60 121h82m-64 -7h32" stroke="#ffdfae" stroke-width="2" opacity=".55" stroke-linecap="round" />
        <path d="M0 160L56 119 105 145 146 117 181 146 201 137 224 153 276 106 320 129V200H0Z" fill="#ab6283" />
        <path d="M0 131L35 145 112 80 159 137 169 135 205 171 246 135 263 147 320 112V201H0Z" fill="#4a4880" />
        <path d="M42 139L112 80 86 122 83 112ZM112 80L144 119 122 104 117 112Z" fill="#ffbea0" />
        <path d="M0 132L31 135 96 162 150 178 215 183 275 153 320 139V205H0Z" fill="#263860" />
        <path d="M0 189H320V282H0Z" :fill="'url(#' + id + 'lake)'" />
        <path d="M176 192h48m-55 5h66m-54 6h37m-30 6h26m-42 6h54m-42 8h34m-25 9h12" stroke="#fff1b7" stroke-width="3" stroke-linecap="round" />
        <path d="M0 157L52 179 143 201 0 215ZM320 170L273 186 228 197 320 210Z" fill="#182e4a" />
        <g fill="#0a1c30">
          <path d="M0 207L89 227 144 255 191 268 279 230 320 214V288H0Z" />
          <use v-for="(h,i) in [2,1.3,1.7,.95,.6,1,.65,.5,.75,.35,.32]" :key="i" :href="'#' + id + 'pine'" :transform="'translate('+(15+i*12)+' '+(215+i*4)+') scale('+h+')'" />
          <use v-for="(h,i) in [2.4,1.2,1.85,1,.6,1.25,.84,.5,.74,.3]" :key="i" :href="'#' + id + 'pine'" :transform="'translate('+(304-i*12)+' '+(226+i*4)+') scale('+h+')'" />
        </g>
      </g>
      <g stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" fill="none">
        <path d="M36 323L23 310C14 299 29 289 36 300C44 289 58 299 49 310Z" stroke="#fb7185" :fill="liked ? '#fb7185' : 'none'" />
        <path d="M71 322L73 316A12 12 0 1 1 79 320ZM111 299L138 295 129 322 124 308ZM124 308L138 295M276 296H295V322L285 315 276 322Z" stroke="#b6c7dc" />
      </g>
    </svg>
  </div>
</template>

<style scoped>
.post { position: relative; flex: none; width: 280px; isolation: isolate }
svg { display: block; width: 100%; filter: drop-shadow(0 14px 18px #0004) }
.prints { transform: rotate(5deg); margin-right: 56px }
.prints::before, .prints::after {
  content: ''; position: absolute; inset: 0; z-index: -1;
  background: #153449; border: 1.5px solid #458da0; border-radius: 22px;
  transform: translate(-36px, -6px) rotate(-17deg);
}
.prints::after { background: #252e52; border-color: #6879ae; transform: translate(-15px, -4px) rotate(-9deg) }
</style>
