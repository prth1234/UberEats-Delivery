import{l as v,m as w,o,f as l,t as c,n as f,b,d as k,k as u,e as te,w as q,v as L,x as Q,j as n,g as m,y as P,T as R,z as T,s as x,u as S,p as ae,A as j,F as ne,B as oe}from"./vue.esm-bundler-D2v2TuTM.js";import{_ as p}from"./_plugin-vue_export-helper-DlAUqK2U.js";import{U as H}from"./UeButton-CrhK8rFr.js";const se=["src","alt"],le={key:1},G={__name:"UeAvatar",props:{src:{type:String,default:""},name:{type:String,default:"U"},size:{type:String,default:"md",validator:e=>["sm","md","lg"].includes(e)}},setup(e){const s=e,a=v(!1),d=w(()=>s.name.split(/\s+/).filter(Boolean).slice(0,2).map(r=>r[0].toUpperCase()).join("")||"U");return(r,i)=>(o(),l("div",{class:f(["ue-avatar",[`ue-avatar--${e.size}`]])},[e.src&&!a.value?(o(),l("img",{key:0,src:e.src,alt:e.name,onError:i[0]||(i[0]=t=>a.value=!0)},null,40,se)):(o(),l("span",le,c(d.value),1))],2))}},re=p(G,[["__scopeId","data-v-d5a4db12"]]);G.__docgenInfo={exportName:"default",displayName:"UeAvatar",description:"",tags:{},props:[{name:"src",type:{name:"string"},defaultValue:{func:!1,value:"''"}},{name:"name",type:{name:"string"},defaultValue:{func:!1,value:"'U'"}},{name:"size",type:{name:"string"},defaultValue:{func:!1,value:"'md'"},values:["sm","md","lg"]}],sourceFiles:["/Users/parthsingh/Documents/Uber-Eats/UberEats-Delivery/src/design-system/components/UeAvatar.vue"]};const K={__name:"UeCard",props:{to:{type:[String,Object],default:null},interactive:{type:Boolean,default:!1},elevated:{type:Boolean,default:!1},padding:{type:String,default:"md",validator:e=>["none","sm","md","lg"].includes(e)}},setup(e){return(s,a)=>(o(),b(te(e.to?"router-link":"div"),{to:e.to||void 0,class:f(["ue-card",[`ue-card--pad-${e.padding}`,{"is-interactive":e.interactive||!!e.to,"is-elevated":e.elevated}]])},{default:k(()=>[u(s.$slots,"default",{},void 0,!0)]),_:3},8,["to","class"]))}},de=p(K,[["__scopeId","data-v-e3a8ac4d"]]);K.__docgenInfo={exportName:"default",displayName:"UeCard",description:"",tags:{},props:[{name:"to",type:{name:"string|object"},defaultValue:{func:!1,value:"null"}},{name:"interactive",type:{name:"boolean"},defaultValue:{func:!1,value:"false"}},{name:"elevated",type:{name:"boolean"},defaultValue:{func:!1,value:"false"}},{name:"padding",type:{name:"string"},defaultValue:{func:!1,value:"'md'"},values:["none","sm","md","lg"]}],slots:[{name:"default"}],sourceFiles:["/Users/parthsingh/Documents/Uber-Eats/UberEats-Delivery/src/design-system/components/UeCard.vue"]};const ie=e=>(x("data-v-13fb51dd"),e=e(),S(),e),ue={class:"ue-drawer__header"},ce={class:"ue-drawer__title"},me=ie(()=>n("svg",{width:"18",height:"18",viewBox:"0 0 24 24",fill:"none",stroke:"currentColor","stroke-width":"2.2"},[n("path",{d:"M18 6 6 18M6 6l12 12","stroke-linecap":"round"})],-1)),pe=[me],fe={class:"ue-drawer__body"},ve={key:0,class:"ue-drawer__footer"},Y={__name:"UeDrawer",props:{modelValue:{type:Boolean,default:!1},title:{type:String,default:""},side:{type:String,default:"right",validator:e=>["left","right"].includes(e)}},emits:["update:modelValue"],setup(e,{emit:s}){const a=e,d=s;function r(){d("update:modelValue",!1)}function i(t){t.key==="Escape"&&a.modelValue&&r()}return q(()=>a.modelValue,t=>{t?(window.addEventListener("keydown",i),document.body.style.overflow="hidden"):(window.removeEventListener("keydown",i),document.body.style.overflow="")}),L(()=>{window.removeEventListener("keydown",i),document.body.style.overflow=""}),(t,_)=>(o(),b(T,{to:"body"},[Q(R,{name:"ue-drawer"},{default:k(()=>[e.modelValue?(o(),l("div",{key:0,class:"ue-drawer__backdrop",role:"dialog","aria-modal":"true",onClick:P(r,["self"])},[n("aside",{class:f(["ue-drawer__panel",[`ue-drawer__panel--${e.side}`]])},[n("header",ue,[u(t.$slots,"header",{},()=>[n("h3",ce,c(e.title),1)],!0),n("button",{type:"button",class:"ue-drawer__close ue-focus-ring","aria-label":"Close drawer",onClick:r},pe)]),n("div",fe,[u(t.$slots,"default",{},void 0,!0)]),t.$slots.footer?(o(),l("footer",ve,[u(t.$slots,"footer",{},void 0,!0)])):m("",!0)],2)])):m("",!0)]),_:3})]))}},ye=p(Y,[["__scopeId","data-v-13fb51dd"]]);Y.__docgenInfo={exportName:"default",displayName:"UeDrawer",description:"",tags:{},props:[{name:"modelValue",type:{name:"boolean"},defaultValue:{func:!1,value:"false"}},{name:"title",type:{name:"string"},defaultValue:{func:!1,value:"''"}},{name:"side",type:{name:"string"},defaultValue:{func:!1,value:"'right'"},values:["left","right"]}],events:[{name:"update:modelValue"}],slots:[{name:"header"},{name:"default"},{name:"footer"}],sourceFiles:["/Users/parthsingh/Documents/Uber-Eats/UberEats-Delivery/src/design-system/components/UeDrawer.vue"]};const ge={class:"ue-empty"},he={key:0,class:"ue-empty__icon"},Ue={class:"ue-empty__title"},_e={key:1,class:"ue-empty__desc"},we={key:2,class:"ue-empty__action"},X={__name:"UeEmptyState",props:{icon:{type:String,default:""},title:{type:String,required:!0},description:{type:String,default:""}},setup(e){return(s,a)=>(o(),l("div",ge,[s.$slots.icon||e.icon?(o(),l("div",he,[u(s.$slots,"icon",{},()=>[ae(c(e.icon),1)],!0)])):m("",!0),n("h3",Ue,c(e.title),1),e.description?(o(),l("p",_e,c(e.description),1)):m("",!0),s.$slots.action?(o(),l("div",we,[u(s.$slots,"action",{},void 0,!0)])):m("",!0)]))}},be=p(X,[["__scopeId","data-v-9952f43f"]]);X.__docgenInfo={exportName:"default",displayName:"UeEmptyState",description:"",tags:{},props:[{name:"icon",type:{name:"string"},defaultValue:{func:!1,value:"''"}},{name:"title",type:{name:"string"},required:!0},{name:"description",type:{name:"string"},defaultValue:{func:!1,value:"''"}}],slots:[{name:"icon"},{name:"action"}],sourceFiles:["/Users/parthsingh/Documents/Uber-Eats/UberEats-Delivery/src/design-system/components/UeEmptyState.vue"]};const ke=e=>(x("data-v-f816274b"),e=e(),S(),e),xe={key:0,class:"ue-modal__header"},Se={class:"ue-modal__title"},Ve=ke(()=>n("svg",{width:"18",height:"18",viewBox:"0 0 24 24",fill:"none",stroke:"currentColor","stroke-width":"2.2"},[n("path",{d:"M18 6 6 18M6 6l12 12","stroke-linecap":"round"})],-1)),Ce=[Ve],$e={class:"ue-modal__body"},Be={key:1,class:"ue-modal__footer"},J={__name:"UeModal",props:{modelValue:{type:Boolean,default:!1},title:{type:String,default:""},size:{type:String,default:"md",validator:e=>["sm","md","lg"].includes(e)},closeOnBackdrop:{type:Boolean,default:!0}},emits:["update:modelValue","close"],setup(e,{emit:s}){const a=e,d=s;function r(){!a.closeOnBackdrop&&a.modelValue||(d("update:modelValue",!1),d("close"))}function i(t){t.key==="Escape"&&a.modelValue&&(d("update:modelValue",!1),d("close"))}return q(()=>a.modelValue,t=>{t?(window.addEventListener("keydown",i),document.body.style.overflow="hidden"):(window.removeEventListener("keydown",i),document.body.style.overflow="")}),L(()=>{window.removeEventListener("keydown",i),document.body.style.overflow=""}),(t,_)=>(o(),b(T,{to:"body"},[Q(R,{name:"ue-modal"},{default:k(()=>[e.modelValue?(o(),l("div",{key:0,class:"ue-modal__backdrop",role:"dialog","aria-modal":"true",onClick:P(r,["self"])},[n("div",{class:f(["ue-modal__panel",[`ue-modal__panel--${e.size}`]])},[e.title||t.$slots.header?(o(),l("header",xe,[u(t.$slots,"header",{},()=>[n("h3",Se,c(e.title),1)],!0),n("button",{type:"button",class:"ue-modal__close ue-focus-ring","aria-label":"Close",onClick:r},Ce)])):m("",!0),n("div",$e,[u(t.$slots,"default",{},void 0,!0)]),t.$slots.footer?(o(),l("footer",Be,[u(t.$slots,"footer",{},void 0,!0)])):m("",!0)],2)])):m("",!0)]),_:3})]))}},Ee=p(J,[["__scopeId","data-v-f816274b"]]);J.__docgenInfo={exportName:"default",displayName:"UeModal",description:"",tags:{},props:[{name:"modelValue",type:{name:"boolean"},defaultValue:{func:!1,value:"false"}},{name:"title",type:{name:"string"},defaultValue:{func:!1,value:"''"}},{name:"size",type:{name:"string"},defaultValue:{func:!1,value:"'md'"},values:["sm","md","lg"]},{name:"closeOnBackdrop",type:{name:"boolean"},defaultValue:{func:!1,value:"true"}}],events:[{name:"update:modelValue"},{name:"close"}],slots:[{name:"header"},{name:"default"},{name:"footer"}],sourceFiles:["/Users/parthsingh/Documents/Uber-Eats/UberEats-Delivery/src/design-system/components/UeModal.vue"]};const V=e=>(x("data-v-80e5c615"),e=e(),S(),e),De=["disabled"],Oe={key:0,width:"14",height:"14",viewBox:"0 0 24 24",fill:"none",stroke:"currentColor","stroke-width":"2.2"},Ie=V(()=>n("path",{d:"M3 6h18M8 6V4h8v2M19 6l-1 14H6L5 6","stroke-linecap":"round","stroke-linejoin":"round"},null,-1)),Ne=[Ie],Me={key:1,width:"14",height:"14",viewBox:"0 0 24 24",fill:"none",stroke:"currentColor","stroke-width":"2.5"},ze=V(()=>n("path",{d:"M5 12h14","stroke-linecap":"round"},null,-1)),Ae=[ze],Fe={class:"ue-stepper__value"},qe=["disabled"],Le=V(()=>n("svg",{width:"14",height:"14",viewBox:"0 0 24 24",fill:"none",stroke:"currentColor","stroke-width":"2.5"},[n("path",{d:"M12 5v14M5 12h14","stroke-linecap":"round"})],-1)),Qe=[Le],W={__name:"UeQuantityStepper",props:{modelValue:{type:Number,default:1},min:{type:Number,default:0},max:{type:Number,default:99},allowRemove:{type:Boolean,default:!0},size:{type:String,default:"md",validator:e=>["sm","md"].includes(e)}},emits:["update:modelValue","change"],setup(e,{emit:s}){const a=e,d=s;function r(){if(a.modelValue<=a.min)return;const t=a.modelValue-1;d("update:modelValue",t),d("change",t)}function i(){if(a.modelValue>=a.max)return;const t=a.modelValue+1;d("update:modelValue",t),d("change",t)}return(t,_)=>(o(),l("div",{class:f(["ue-stepper",[`ue-stepper--${e.size}`]])},[n("button",{type:"button",class:"ue-stepper__btn ue-focus-ring",disabled:e.modelValue<=e.min,"aria-label":"Decrease quantity",onClick:r},[e.modelValue===1&&e.allowRemove?(o(),l("svg",Oe,Ne)):(o(),l("svg",Me,Ae))],8,De),n("span",Fe,c(e.modelValue),1),n("button",{type:"button",class:"ue-stepper__btn ue-focus-ring",disabled:e.modelValue>=e.max,"aria-label":"Increase quantity",onClick:i},Qe,8,qe)],2))}},Pe=p(W,[["__scopeId","data-v-80e5c615"]]);W.__docgenInfo={exportName:"default",displayName:"UeQuantityStepper",description:"",tags:{},props:[{name:"modelValue",type:{name:"number"},defaultValue:{func:!1,value:"1"}},{name:"min",type:{name:"number"},defaultValue:{func:!1,value:"0"}},{name:"max",type:{name:"number"},defaultValue:{func:!1,value:"99"}},{name:"allowRemove",type:{name:"boolean"},defaultValue:{func:!1,value:"true"}},{name:"size",type:{name:"string"},defaultValue:{func:!1,value:"'md'"},values:["sm","md"]}],events:[{name:"update:modelValue"},{name:"change"}],sourceFiles:["/Users/parthsingh/Documents/Uber-Eats/UberEats-Delivery/src/design-system/components/UeQuantityStepper.vue"]};const Re={class:"ue-seg",role:"tablist"},Te=["aria-selected","onClick"],Z={__name:"UeSegmentedControl",props:{modelValue:{type:[String,Number],required:!0},options:{type:Array,required:!0}},emits:["update:modelValue"],setup(e){const s=e,a=w(()=>Math.max(0,s.options.findIndex(r=>r.value===s.modelValue))),d=w(()=>({width:`calc((100% - 6px) / ${s.options.length||1})`,transform:`translateX(${a.value*100}%)`}));return(r,i)=>(o(),l("div",Re,[n("div",{class:"ue-seg__thumb",style:j(d.value)},null,4),(o(!0),l(ne,null,oe(e.options,t=>(o(),l("button",{key:t.value,type:"button",role:"tab","aria-selected":e.modelValue===t.value,class:f(["ue-seg__btn ue-focus-ring",{"is-active":e.modelValue===t.value}]),onClick:_=>r.$emit("update:modelValue",t.value)},c(t.label),11,Te))),128))]))}},je=p(Z,[["__scopeId","data-v-8cb41043"]]);Z.__docgenInfo={exportName:"default",displayName:"UeSegmentedControl",description:"",tags:{},props:[{name:"modelValue",type:{name:"string|number"},required:!0},{name:"options",type:{name:"array"},required:!0}],events:[{name:"update:modelValue"}],sourceFiles:["/Users/parthsingh/Documents/Uber-Eats/UberEats-Delivery/src/design-system/components/UeSegmentedControl.vue"]};const ee={__name:"UeSkeleton",props:{variant:{type:String,default:"rect",validator:e=>["rect","text","circle"].includes(e)},width:{type:String,default:"100%"},height:{type:String,default:"16px"},radius:{type:String,default:""}},setup(e){return(s,a)=>(o(),l("div",{class:f(["ue-skeleton",[`ue-skeleton--${e.variant}`]]),style:j({width:e.width,height:e.height,borderRadius:e.radius||void 0}),"aria-hidden":"true"},null,6))}},He=p(ee,[["__scopeId","data-v-55455bfa"]]);ee.__docgenInfo={exportName:"default",displayName:"UeSkeleton",description:"",tags:{},props:[{name:"variant",type:{name:"string"},defaultValue:{func:!1,value:"'rect'"},values:["rect","text","circle"]},{name:"width",type:{name:"string"},defaultValue:{func:!1,value:"'100%'"}},{name:"height",type:{name:"string"},defaultValue:{func:!1,value:"'16px'"}},{name:"radius",type:{name:"string"},defaultValue:{func:!1,value:"''"}}],sourceFiles:["/Users/parthsingh/Documents/Uber-Eats/UberEats-Delivery/src/design-system/components/UeSkeleton.vue"]};const Xe={title:"Design System/Controls & Overlays",tags:["autodocs"]},y={render:()=>({components:{UeSegmentedControl:je,UeQuantityStepper:Pe,UeAvatar:re},setup:()=>({mode:v("delivery"),qty:v(2),modes:[{label:"Delivery",value:"delivery"},{label:"Pickup",value:"pickup"}]}),template:`
      <div style="display: flex; flex-wrap: wrap; gap: 28px; align-items: center;">
        <UeSegmentedControl v-model="mode" :options="modes" />
        <UeQuantityStepper v-model="qty" />
        <div style="display: flex; gap: 10px; align-items: center;">
          <UeAvatar name="Parth Singh" size="sm" />
          <UeAvatar name="Parth Singh" size="md" />
          <UeAvatar name="Alex Demo" size="lg" />
        </div>
      </div>
    `})},g={render:()=>({components:{UeCard:de,UeSkeleton:He},template:`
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
    `})},h={render:()=>({components:{UeButton:H,UeModal:Ee,UeDrawer:ye},setup:()=>({modalOpen:v(!1),drawerOpen:v(!1)}),template:`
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
    `})},U={render:()=>({components:{UeEmptyState:be,UeButton:H},template:`
      <UeEmptyState icon="🍽️" title="No restaurants found" description="Try clearing one of your filters or searching for another cuisine.">
        <template #action>
          <UeButton variant="brand" pill>Reset Filters</UeButton>
        </template>
      </UeEmptyState>
    `})};var C,$,B;y.parameters={...y.parameters,docs:{...(C=y.parameters)==null?void 0:C.docs,source:{originalSource:`{
  render: () => ({
    components: {
      UeSegmentedControl,
      UeQuantityStepper,
      UeAvatar
    },
    setup: () => ({
      mode: ref('delivery'),
      qty: ref(2),
      modes: [{
        label: 'Delivery',
        value: 'delivery'
      }, {
        label: 'Pickup',
        value: 'pickup'
      }]
    }),
    template: \`
      <div style="display: flex; flex-wrap: wrap; gap: 28px; align-items: center;">
        <UeSegmentedControl v-model="mode" :options="modes" />
        <UeQuantityStepper v-model="qty" />
        <div style="display: flex; gap: 10px; align-items: center;">
          <UeAvatar name="Parth Singh" size="sm" />
          <UeAvatar name="Parth Singh" size="md" />
          <UeAvatar name="Alex Demo" size="lg" />
        </div>
      </div>
    \`
  })
}`,...(B=($=y.parameters)==null?void 0:$.docs)==null?void 0:B.source}}};var E,D,O;g.parameters={...g.parameters,docs:{...(E=g.parameters)==null?void 0:E.docs,source:{originalSource:`{
  render: () => ({
    components: {
      UeCard,
      UeSkeleton
    },
    template: \`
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
    \`
  })
}`,...(O=(D=g.parameters)==null?void 0:D.docs)==null?void 0:O.source}}};var I,N,M;h.parameters={...h.parameters,docs:{...(I=h.parameters)==null?void 0:I.docs,source:{originalSource:`{
  render: () => ({
    components: {
      UeButton,
      UeModal,
      UeDrawer
    },
    setup: () => ({
      modalOpen: ref(false),
      drawerOpen: ref(false)
    }),
    template: \`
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
    \`
  })
}`,...(M=(N=h.parameters)==null?void 0:N.docs)==null?void 0:M.source}}};var z,A,F;U.parameters={...U.parameters,docs:{...(z=U.parameters)==null?void 0:z.docs,source:{originalSource:`{
  render: () => ({
    components: {
      UeEmptyState,
      UeButton
    },
    template: \`
      <UeEmptyState icon="🍽️" title="No restaurants found" description="Try clearing one of your filters or searching for another cuisine.">
        <template #action>
          <UeButton variant="brand" pill>Reset Filters</UeButton>
        </template>
      </UeEmptyState>
    \`
  })
}`,...(F=(A=U.parameters)==null?void 0:A.docs)==null?void 0:F.source}}};const Je=["Controls","SkeletonsAndCard","ModalAndDrawer","EmptyState"];export{y as Controls,U as EmptyState,h as ModalAndDrawer,g as SkeletonsAndCard,Je as __namedExportsOrder,Xe as default};
