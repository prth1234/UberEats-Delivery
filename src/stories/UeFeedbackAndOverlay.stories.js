import { ref } from 'vue';
import UeAvatar from '../design-system/components/UeAvatar.vue';
import UeButton from '../design-system/components/UeButton.vue';
import UeCard from '../design-system/components/UeCard.vue';
import UeDrawer from '../design-system/components/UeDrawer.vue';
import UeEmptyState from '../design-system/components/UeEmptyState.vue';
import UeModal from '../design-system/components/UeModal.vue';
import UeQuantityStepper from '../design-system/components/UeQuantityStepper.vue';
import UeSegmentedControl from '../design-system/components/UeSegmentedControl.vue';
import UeSkeleton from '../design-system/components/UeSkeleton.vue';

export default {
  title: 'Design System/Controls & Overlays',
  tags: ['autodocs'],
};

export const Controls = {
  render: () => ({
    components: { UeSegmentedControl, UeQuantityStepper, UeAvatar },
    setup: () => ({
      mode: ref('delivery'),
      qty: ref(2),
      modes: [
        { label: 'Delivery', value: 'delivery' },
        { label: 'Pickup', value: 'pickup' },
      ],
    }),
    template: `
      <div style="display: flex; flex-wrap: wrap; gap: 28px; align-items: center;">
        <UeSegmentedControl v-model="mode" :options="modes" />
        <UeQuantityStepper v-model="qty" />
        <div style="display: flex; gap: 10px; align-items: center;">
          <UeAvatar name="Parth Singh" size="sm" />
          <UeAvatar name="Parth Singh" size="md" />
          <UeAvatar name="Alex Demo" size="lg" />
        </div>
      </div>
    `,
  }),
};

export const SkeletonsAndCard = {
  render: () => ({
    components: { UeCard, UeSkeleton },
    template: `
      <div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 18px; max-width: 600px;">
        <UeCard interactive elevated padding="md">
          <h4 style="margin: 0 0 6px;">Elevated Interactive Card</h4>
          <p style="margin: 0; font-size: 14px; color: var(--ue-text-secondary);">Hover to see the smooth lift and border highlight.</p>
        </UeCard>
        <UeCard padding="sm">
          <UeSkeleton height="100px" />
          <UeSkeleton variant="text" width="70%" height="14px" style="margin-top: 10px;" />
          <UeSkeleton variant="text" width="45%" height="12px" style="margin-top: 6px;" />
        </UeCard>
      </div>
    `,
  }),
};

export const ModalAndDrawer = {
  render: () => ({
    components: { UeButton, UeModal, UeDrawer },
    setup: () => ({ modalOpen: ref(false), drawerOpen: ref(false) }),
    template: `
      <div style="display: flex; gap: 12px;">
        <UeButton variant="brand" pill @click="modalOpen = true">Open Modal</UeButton>
        <UeButton variant="outline" pill @click="drawerOpen = true">Open Cart Drawer</UeButton>
        <UeModal v-model="modalOpen" title="Customize your order">
          <p style="margin: 0; color: var(--ue-text-secondary);">Choose your preferred size, sides, and dipping sauces.</p>
          <template #footer>
            <UeButton variant="ghost" @click="modalOpen = false">Cancel</UeButton>
            <UeButton variant="brand" pill @click="modalOpen = false">Add to Cart</UeButton>
          </template>
        </UeModal>
        <UeDrawer v-model="drawerOpen" title="Your Cart (2)">
          <p style="margin: 0; color: var(--ue-text-secondary);">Slide-out cart drawer rendered with the design system tokens.</p>
          <template #footer>
            <UeButton variant="brand" pill block @click="drawerOpen = false">Go to Checkout</UeButton>
          </template>
        </UeDrawer>
      </div>
    `,
  }),
};

export const EmptyState = {
  render: () => ({
    components: { UeEmptyState, UeButton },
    template: `
      <UeEmptyState icon="🍽️" title="No restaurants found" description="Try clearing one of your filters or searching for another cuisine.">
        <template #action>
          <UeButton variant="brand" pill>Reset Filters</UeButton>
        </template>
      </UeEmptyState>
    `,
  }),
};
