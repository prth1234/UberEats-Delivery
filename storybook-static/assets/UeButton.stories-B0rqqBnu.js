import{U as a}from"./UeButton-CrhK8rFr.js";import"./vue.esm-bundler-D2v2TuTM.js";import"./_plugin-vue_export-helper-DlAUqK2U.js";const v={title:"Design System/UeButton",component:a,tags:["autodocs"],argTypes:{variant:{control:"select",options:["primary","brand","secondary","outline","ghost","danger"]},size:{control:"select",options:["sm","md","lg"]}}},t={args:{variant:"primary",size:"md",pill:!0},render:B=>({components:{UeButton:a},setup:()=>({args:B}),template:'<UeButton v-bind="args">Add to Cart • $12.29</UeButton>'})},n={render:()=>({components:{UeButton:a},template:`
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
    `})},e={render:()=>({components:{UeButton:a},template:`
      <div style="display: flex; gap: 12px; align-items: center;">
        <UeButton size="sm" variant="brand" pill>Small</UeButton>
        <UeButton size="md" variant="brand" pill>Medium</UeButton>
        <UeButton size="lg" variant="brand" pill>Large</UeButton>
      </div>
    `})};var r,o,i;t.parameters={...t.parameters,docs:{...(r=t.parameters)==null?void 0:r.docs,source:{originalSource:`{
  args: {
    variant: 'primary',
    size: 'md',
    pill: true
  },
  render: args => ({
    components: {
      UeButton
    },
    setup: () => ({
      args
    }),
    template: '<UeButton v-bind="args">Add to Cart • $12.29</UeButton>'
  })
}`,...(i=(o=t.parameters)==null?void 0:o.docs)==null?void 0:i.source}}};var l,s,p;n.parameters={...n.parameters,docs:{...(l=n.parameters)==null?void 0:l.docs,source:{originalSource:`{
  render: () => ({
    components: {
      UeButton
    },
    template: \`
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
    \`
  })
}`,...(p=(s=n.parameters)==null?void 0:s.docs)==null?void 0:p.source}}};var u,d,m;e.parameters={...e.parameters,docs:{...(u=e.parameters)==null?void 0:u.docs,source:{originalSource:`{
  render: () => ({
    components: {
      UeButton
    },
    template: \`
      <div style="display: flex; gap: 12px; align-items: center;">
        <UeButton size="sm" variant="brand" pill>Small</UeButton>
        <UeButton size="md" variant="brand" pill>Medium</UeButton>
        <UeButton size="lg" variant="brand" pill>Large</UeButton>
      </div>
    \`
  })
}`,...(m=(d=e.parameters)==null?void 0:d.docs)==null?void 0:m.source}}};const y=["Primary","AllVariants","Sizes"];export{n as AllVariants,t as Primary,e as Sizes,y as __namedExportsOrder,v as default};
