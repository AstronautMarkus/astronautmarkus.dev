<script setup lang="ts">
// One labelled field of the contact-style forms (contact.css): label with the
// required mark, the control in the slot, and its error when `invalid`.
defineProps<{ id: string; label: string; error: string; invalid: boolean }>()
</script>

<template>
  <div class="form-group" :class="{ 'has-error': invalid }">
    <label :for="id">{{ label }} <span class="required">*</span></label>
    <slot />
    <span v-if="invalid" class="field-error">{{ error }}</span>
  </div>
</template>
