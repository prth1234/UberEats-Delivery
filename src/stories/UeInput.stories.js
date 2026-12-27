import { ref } from 'vue';
import UeInput from '../design-system/components/UeInput.vue';

export default {
  title: 'Design System/UeInput',
  component: UeInput,
  tags: ['autodocs'],
};

export const Default = {
  render: () => ({
    components: { UeInput },
    setup: () => ({ email: ref(''), pass: ref(''), search: ref('') }),
    template: `
      <div style="display: grid; gap: 18px; max-width: 420px;">
        <UeInput v-model="search" pill clearable placeholder="Search restaurants or dishes..." />
        <UeInput v-model="email" label="Email address" type="email" placeholder="you@example.com" required />
        <UeInput v-model="pass" label="Password" type="password" placeholder="Enter password" hint="At least 6 characters" />
        <UeInput model-value="wrong-email" label="Validation Error" error="Please enter a valid email address." />
      </div>
    `,
  }),
};
