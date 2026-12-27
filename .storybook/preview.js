import '../src/design-system/tokens.css';

/** @type { import('@storybook/vue3').Preview } */
const preview = {
  globalTypes: {
    theme: {
      name: 'Theme',
      description: 'Global theme for Uber Eats Design System',
      defaultValue: 'dark',
      toolbar: {
        icon: 'circlehollow',
        items: [
          { value: 'dark', title: 'Dark Mode', icon: 'moon' },
          { value: 'light', title: 'Light Mode', icon: 'sun' },
        ],
        dynamicTitle: true,
      },
    },
  },
  decorators: [
    (story, context) => {
      const theme = context.globals.theme || 'dark';
      document.documentElement.setAttribute('data-theme', theme);
      return {
        components: { story },
        template: `
          <div style="padding: 28px; min-height: 180px; background: var(--ue-bg-canvas); color: var(--ue-text-primary); font-family: var(--ue-font-sans);">
            <story />
          </div>
        `,
      };
    },
  ],
  parameters: {
    layout: 'fullscreen',
    controls: {
      matchers: {
        color: /(background|color)$/i,
        date: /Date$/i,
      },
    },
    backgrounds: { disable: true },
  },
};

export default preview;
