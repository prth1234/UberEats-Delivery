import { ref } from 'vue';
import UeBadge from '../design-system/components/UeBadge.vue';
import UeChip from '../design-system/components/UeChip.vue';
import UeRating from '../design-system/components/UeRating.vue';

export default {
  title: 'Design System/Badges, Chips & Ratings',
  tags: ['autodocs'],
};

export const Badges = {
  render: () => ({
    components: { UeBadge },
    template: `
      <div style="display: flex; flex-wrap: wrap; gap: 10px;">
        <UeBadge variant="brand">$0 Delivery Fee</UeBadge>
        <UeBadge variant="brand" tone="solid">New</UeBadge>
        <UeBadge variant="success">Delivered</UeBadge>
        <UeBadge variant="warning">Preparing</UeBadge>
        <UeBadge variant="info">Out for delivery</UeBadge>
        <UeBadge variant="danger">Spicy</UeBadge>
        <UeBadge variant="neutral">Vegetarian</UeBadge>
      </div>
    `,
  }),
};

export const FilterChips = {
  render: () => ({
    components: { UeChip },
    setup: () => ({ selected: ref('offers') }),
    template: `
      <div style="display: flex; flex-wrap: wrap; gap: 10px;">
        <UeChip :active="selected === 'offers'" @click="selected = 'offers'">Offers</UeChip>
        <UeChip :active="selected === 'under30'" @click="selected = 'under30'">Under 30 mins</UeChip>
        <UeChip :active="selected === 'rating'" @click="selected = 'rating'">Rating 4.5+</UeChip>
        <UeChip :active="selected === 'veg'" @click="selected = 'veg'" :count="4">Vegetarian</UeChip>
      </div>
    `,
  }),
};

export const Ratings = {
  render: () => ({
    components: { UeRating },
    template: `
      <div style="display: flex; gap: 16px; align-items: center;">
        <UeRating :value="4.8" />
        <UeRating :value="4.9" :count="1540" />
        <UeRating :value="4.6" :count="980" variant="inline" />
      </div>
    `,
  }),
};
