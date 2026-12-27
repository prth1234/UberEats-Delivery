const v={title:"Design System/Foundations",tags:["autodocs"]},e={render:()=>({setup(){return{tokens:[{name:"Canvas",var:"--ue-bg-canvas",role:"App background"},{name:"Surface",var:"--ue-bg-surface",role:"Cards & sections"},{name:"Elevated",var:"--ue-bg-elevated",role:"Modals & popovers"},{name:"Subtle",var:"--ue-bg-subtle",role:"Pills & secondary fills"},{name:"Brand Green",var:"--ue-brand",role:"Primary accent"},{name:"Text Primary",var:"--ue-text-primary",role:"Headings & body"},{name:"Text Secondary",var:"--ue-text-secondary",role:"Meta & captions"},{name:"Danger",var:"--ue-red-500",role:"Errors & destructive"},{name:"Warning",var:"--ue-amber-500",role:"Ratings & alerts"}]}},template:`
      <div>
        <h2 style="margin: 0 0 6px; font-size: 28px; font-weight: 700;">Color Tokens</h2>
        <p style="margin: 0 0 24px; color: var(--ue-text-secondary);">Switch Dark / Light mode in the Storybook toolbar to inspect adaptive semantic tokens.</p>
        <div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(210px, 1fr)); gap: 16px;">
          <div v-for="t in tokens" :key="t.var" style="border: 1px solid var(--ue-border-subtle); border-radius: 14px; overflow: hidden; background: var(--ue-bg-surface);">
            <div :style="{ height: '84px', background: 'var(' + t.var + ')' }" />
            <div style="padding: 12px;">
              <div style="font-weight: 700; font-size: 14px;">{{ t.name }}</div>
              <div style="font-family: var(--ue-font-mono); font-size: 11px; color: var(--ue-brand-text); margin: 2px 0;">{{ t.var }}</div>
              <div style="font-size: 12px; color: var(--ue-text-secondary);">{{ t.role }}</div>
            </div>
          </div>
        </div>
      </div>
    `})},t={render:()=>({template:`
      <div style="display: flex; flex-direction: column; gap: 22px; max-width: 720px;">
        <div>
          <div style="font-size: 12px; color: var(--ue-text-tertiary); margin-bottom: 4px;">Display / 48px Bold — Uber Move</div>
          <div style="font-size: 48px; font-weight: 700; letter-spacing: -0.03em; line-height: 1.05;">Order food to your door</div>
        </div>
        <div>
          <div style="font-size: 12px; color: var(--ue-text-tertiary); margin-bottom: 4px;">Heading 1 / 36px Bold</div>
          <div style="font-size: 36px; font-weight: 700; letter-spacing: -0.02em;">Best Overall Rating</div>
        </div>
        <div>
          <div style="font-size: 12px; color: var(--ue-text-tertiary); margin-bottom: 4px;">Heading 2 / 22px Bold</div>
          <div style="font-size: 22px; font-weight: 700;">Featured items near HSR Layout</div>
        </div>
        <div>
          <div style="font-size: 12px; color: var(--ue-text-tertiary); margin-bottom: 4px;">Body / 16px Regular</div>
          <div style="font-size: 16px; color: var(--ue-text-secondary);">Freshly prepared meals from your favorite neighborhood restaurants, delivered hot in under 30 minutes.</div>
        </div>
        <div>
          <div style="font-size: 12px; color: var(--ue-text-tertiary); margin-bottom: 4px;">Caption / 12px Medium</div>
          <div style="font-size: 12px; font-weight: 500; color: var(--ue-text-tertiary);">$1.99 Delivery Fee • 18–28 min • 4.8 (1.5k+)</div>
        </div>
      </div>
    `})};var r,n,o;e.parameters={...e.parameters,docs:{...(r=e.parameters)==null?void 0:r.docs,source:{originalSource:`{
  render: () => ({
    setup() {
      const tokens = [{
        name: 'Canvas',
        var: '--ue-bg-canvas',
        role: 'App background'
      }, {
        name: 'Surface',
        var: '--ue-bg-surface',
        role: 'Cards & sections'
      }, {
        name: 'Elevated',
        var: '--ue-bg-elevated',
        role: 'Modals & popovers'
      }, {
        name: 'Subtle',
        var: '--ue-bg-subtle',
        role: 'Pills & secondary fills'
      }, {
        name: 'Brand Green',
        var: '--ue-brand',
        role: 'Primary accent'
      }, {
        name: 'Text Primary',
        var: '--ue-text-primary',
        role: 'Headings & body'
      }, {
        name: 'Text Secondary',
        var: '--ue-text-secondary',
        role: 'Meta & captions'
      }, {
        name: 'Danger',
        var: '--ue-red-500',
        role: 'Errors & destructive'
      }, {
        name: 'Warning',
        var: '--ue-amber-500',
        role: 'Ratings & alerts'
      }];
      return {
        tokens
      };
    },
    template: \`
      <div>
        <h2 style="margin: 0 0 6px; font-size: 28px; font-weight: 700;">Color Tokens</h2>
        <p style="margin: 0 0 24px; color: var(--ue-text-secondary);">Switch Dark / Light mode in the Storybook toolbar to inspect adaptive semantic tokens.</p>
        <div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(210px, 1fr)); gap: 16px;">
          <div v-for="t in tokens" :key="t.var" style="border: 1px solid var(--ue-border-subtle); border-radius: 14px; overflow: hidden; background: var(--ue-bg-surface);">
            <div :style="{ height: '84px', background: 'var(' + t.var + ')' }" />
            <div style="padding: 12px;">
              <div style="font-weight: 700; font-size: 14px;">{{ t.name }}</div>
              <div style="font-family: var(--ue-font-mono); font-size: 11px; color: var(--ue-brand-text); margin: 2px 0;">{{ t.var }}</div>
              <div style="font-size: 12px; color: var(--ue-text-secondary);">{{ t.role }}</div>
            </div>
          </div>
        </div>
      </div>
    \`
  })
}`,...(o=(n=e.parameters)==null?void 0:n.docs)==null?void 0:o.source}}};var i,a,d;t.parameters={...t.parameters,docs:{...(i=t.parameters)==null?void 0:i.docs,source:{originalSource:`{
  render: () => ({
    template: \`
      <div style="display: flex; flex-direction: column; gap: 22px; max-width: 720px;">
        <div>
          <div style="font-size: 12px; color: var(--ue-text-tertiary); margin-bottom: 4px;">Display / 48px Bold — Uber Move</div>
          <div style="font-size: 48px; font-weight: 700; letter-spacing: -0.03em; line-height: 1.05;">Order food to your door</div>
        </div>
        <div>
          <div style="font-size: 12px; color: var(--ue-text-tertiary); margin-bottom: 4px;">Heading 1 / 36px Bold</div>
          <div style="font-size: 36px; font-weight: 700; letter-spacing: -0.02em;">Best Overall Rating</div>
        </div>
        <div>
          <div style="font-size: 12px; color: var(--ue-text-tertiary); margin-bottom: 4px;">Heading 2 / 22px Bold</div>
          <div style="font-size: 22px; font-weight: 700;">Featured items near HSR Layout</div>
        </div>
        <div>
          <div style="font-size: 12px; color: var(--ue-text-tertiary); margin-bottom: 4px;">Body / 16px Regular</div>
          <div style="font-size: 16px; color: var(--ue-text-secondary);">Freshly prepared meals from your favorite neighborhood restaurants, delivered hot in under 30 minutes.</div>
        </div>
        <div>
          <div style="font-size: 12px; color: var(--ue-text-tertiary); margin-bottom: 4px;">Caption / 12px Medium</div>
          <div style="font-size: 12px; font-weight: 500; color: var(--ue-text-tertiary);">$1.99 Delivery Fee • 18–28 min • 4.8 (1.5k+)</div>
        </div>
      </div>
    \`
  })
}`,...(d=(a=t.parameters)==null?void 0:a.docs)==null?void 0:d.source}}};const l=["Colors","Typography"];export{e as Colors,t as Typography,l as __namedExportsOrder,v as default};
