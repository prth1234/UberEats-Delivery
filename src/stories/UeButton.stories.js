import UeButton from '../design-system/components/UeButton.vue';

export default {
  title: 'Design System/UeButton',
  component: UeButton,
  tags: ['autodocs'],
  argTypes: {
    variant: {
      control: 'select',
      options: ['primary', 'brand', 'secondary', 'outline', 'ghost', 'danger'],
    },
    size: {
      control: 'select',
      options: ['sm', 'md', 'lg'],
    },
  },
};

export const Primary = {
  args: { variant: 'primary', size: 'md', pill: true },
  render: (args) => ({
    components: { UeButton },
    setup: () => ({ args }),
    template: '<UeButton v-bind="args">Add to Cart • $12.29</UeButton>',
  }),
};

export const AllVariants = {
  render: () => ({
    components: { UeButton },
    template: `
      <div style="display: flex; flex-wrap: wrap; gap: 12px; align-items: center;">
        <UeButton variant="primary" pill>Primary</UeButton>
        <UeButton variant="brand" pill>Brand Green</UeButton>
        <UeButton variant="secondary" pill>Secondary</UeButton>
        <UeButton variant="outline" pill>Outline</UeButton>
        <UeButton variant="ghost" pill>Ghost</UeButton>
        <UeButton variant="danger" pill>Danger</UeButton>
        <UeButton variant="brand" pill loading>Loading</UeButton>
        <UeButton variant="primary" pill disabled>Disabled</UeButton>
      </div>
    `,
  }),
};

export const Sizes = {
  render: () => ({
    components: { UeButton },
    template: `
      <div style="display: flex; gap: 12px; align-items: center;">
        <UeButton size="sm" variant="brand" pill>Small</UeButton>
        <UeButton size="md" variant="brand" pill>Medium</UeButton>
        <UeButton size="lg" variant="brand" pill>Large</UeButton>
      </div>
    `,
  }),
};
