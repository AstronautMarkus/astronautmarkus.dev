<script setup lang="ts">
// A cable; live kinds (ok, 10G) get a second path the CSS animates as a pulse.
import type { CableKind } from './geometry'

withDefaults(defineProps<{ d: string; kind?: CableKind }>(), { kind: 'ok' })
</script>

<template>
  <path :class="['cable', kind]" :d="d" />
  <path v-if="kind === 'ok' || kind === 'tengig'" :class="['cable', kind, 'pulse']" :d="d" />
</template>
