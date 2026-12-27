import './tokens.css';

import UeButton from './components/UeButton.vue';
import UeInput from './components/UeInput.vue';
import UeBadge from './components/UeBadge.vue';
import UeChip from './components/UeChip.vue';
import UeCard from './components/UeCard.vue';
import UeRating from './components/UeRating.vue';
import UeSegmentedControl from './components/UeSegmentedControl.vue';
import UeQuantityStepper from './components/UeQuantityStepper.vue';
import UeSkeleton from './components/UeSkeleton.vue';
import UeAvatar from './components/UeAvatar.vue';
import UeEmptyState from './components/UeEmptyState.vue';
import UeModal from './components/UeModal.vue';
import UeDrawer from './components/UeDrawer.vue';
import UeToastContainer from './components/UeToastContainer.vue';

export {
  UeButton,
  UeInput,
  UeBadge,
  UeChip,
  UeCard,
  UeRating,
  UeSegmentedControl,
  UeQuantityStepper,
  UeSkeleton,
  UeAvatar,
  UeEmptyState,
  UeModal,
  UeDrawer,
  UeToastContainer,
};

export default {
  install(app) {
    const components = {
      UeButton,
      UeInput,
      UeBadge,
      UeChip,
      UeCard,
      UeRating,
      UeSegmentedControl,
      UeQuantityStepper,
      UeSkeleton,
      UeAvatar,
      UeEmptyState,
      UeModal,
      UeDrawer,
      UeToastContainer,
    };
    Object.entries(components).forEach(([name, comp]) => {
      app.component(name, comp);
    });
  },
};
