import{o as t,f as s,k as d,n as o,j as c,t as u,g as b,m as R,s as $,u as S,l as N}from"./vue.esm-bundler-D2v2TuTM.js";import{_ as p}from"./_plugin-vue_export-helper-DlAUqK2U.js";const x={__name:"UeBadge",props:{variant:{type:String,default:"brand",validator:e=>["brand","neutral","success","warning","danger","info"].includes(e)},tone:{type:String,default:"soft",validator:e=>["soft","solid"].includes(e)},size:{type:String,default:"sm",validator:e=>["sm","md"].includes(e)}},setup(e){return(a,n)=>(t(),s("span",{class:o(["ue-badge",[`ue-badge--${e.variant}`,`ue-badge--${e.tone}`,`ue-badge--${e.size}`]])},[d(a.$slots,"default",{},void 0,!0)],2))}},V=p(x,[["__scopeId","data-v-0e43dc97"]]);x.__docgenInfo={exportName:"default",displayName:"UeBadge",description:"",tags:{},props:[{name:"variant",type:{name:"string"},defaultValue:{func:!1,value:"'brand'"},values:["brand","neutral","success","warning","danger","info"]},{name:"tone",type:{name:"string"},defaultValue:{func:!1,value:"'soft'"},values:["soft","solid"]},{name:"size",type:{name:"string"},defaultValue:{func:!1,value:"'sm'"},values:["sm","md"]}],slots:[{name:"default"}],sourceFiles:["/Users/parthsingh/Documents/Uber-Eats/UberEats-Delivery/src/design-system/components/UeBadge.vue"]};const D={key:0,class:"ue-chip__count"},k={__name:"UeChip",props:{active:{type:Boolean,default:!1},count:{type:Number,default:null}},emits:["click"],setup(e){return(a,n)=>(t(),s("button",{type:"button",class:o(["ue-chip ue-focus-ring",{"is-active":e.active}]),onClick:n[0]||(n[0]=g=>a.$emit("click",g))},[d(a.$slots,"prefix",{},void 0,!0),c("span",null,[d(a.$slots,"default",{},void 0,!0)]),e.count!==null?(t(),s("span",D,u(e.count),1)):b("",!0),d(a.$slots,"suffix",{},void 0,!0)],2))}},F=p(k,[["__scopeId","data-v-19053b9f"]]);k.__docgenInfo={exportName:"default",displayName:"UeChip",description:"",tags:{},props:[{name:"active",type:{name:"boolean"},defaultValue:{func:!1,value:"false"}},{name:"count",type:{name:"number"},defaultValue:{func:!1,value:"null"}}],events:[{name:"click"}],slots:[{name:"prefix"},{name:"default"},{name:"suffix"}],sourceFiles:["/Users/parthsingh/Documents/Uber-Eats/UberEats-Delivery/src/design-system/components/UeChip.vue"]};const I=e=>($("data-v-06de53f1"),e=e(),S(),e),E=I(()=>c("svg",{width:"13",height:"13",viewBox:"0 0 24 24",fill:"currentColor","aria-hidden":"true"},[c("path",{d:"M12 2l2.9 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l7.1-1.01L12 2z"})],-1)),z={class:"ue-rating__value"},O={key:0,class:"ue-rating__count"},w={__name:"UeRating",props:{value:{type:Number,required:!0},count:{type:Number,default:null},variant:{type:String,default:"pill",validator:e=>["pill","inline"].includes(e)}},setup(e){const a=e,n=R(()=>a.count===null?"":a.count>=1e3?`${(a.count/1e3).toFixed(1)}k+`:`${a.count}`);return(g,q)=>(t(),s("span",{class:o(["ue-rating",[`ue-rating--${e.variant}`]])},[E,c("span",z,u(Number(e.value).toFixed(1)),1),e.count!==null?(t(),s("span",O,"("+u(n.value)+")",1)):b("",!0)],2))}},L=p(w,[["__scopeId","data-v-06de53f1"]]);w.__docgenInfo={exportName:"default",displayName:"UeRating",description:"",tags:{},props:[{name:"value",type:{name:"number"},required:!0},{name:"count",type:{name:"number"},defaultValue:{func:!1,value:"null"}},{name:"variant",type:{name:"string"},defaultValue:{func:!1,value:"'pill'"},values:["pill","inline"]}],sourceFiles:["/Users/parthsingh/Documents/Uber-Eats/UberEats-Delivery/src/design-system/components/UeRating.vue"]};const A={title:"Design System/Badges, Chips & Ratings",tags:["autodocs"]},i={render:()=>({components:{UeBadge:V},template:`
      <div style="display: flex; flex-wrap: wrap; gap: 10px;">
        <UeBadge variant="brand">$0 Delivery Fee</UeBadge>
        <UeBadge variant="brand" tone="solid">New</UeBadge>
        <UeBadge variant="success">Delivered</UeBadge>
        <UeBadge variant="warning">Preparing</UeBadge>
        <UeBadge variant="info">Out for delivery</UeBadge>
        <UeBadge variant="danger">Spicy</UeBadge>
        <UeBadge variant="neutral">Vegetarian</UeBadge>
      </div>
    `})},r={render:()=>({components:{UeChip:F},setup:()=>({selected:N("offers")}),template:`
      <div style="display: flex; flex-wrap: wrap; gap: 10px;">
        <UeChip :active="selected === 'offers'" @click="selected = 'offers'">Offers</UeChip>
        <UeChip :active="selected === 'under30'" @click="selected = 'under30'">Under 30 mins</UeChip>
        <UeChip :active="selected === 'rating'" @click="selected = 'rating'">Rating 4.5+</UeChip>
        <UeChip :active="selected === 'veg'" @click="selected = 'veg'" :count="4">Vegetarian</UeChip>
      </div>
    `})},l={render:()=>({components:{UeRating:L},template:`
      <div style="display: flex; gap: 16px; align-items: center;">
        <UeRating :value="4.8" />
        <UeRating :value="4.9" :count="1540" />
        <UeRating :value="4.6" :count="980" variant="inline" />
      </div>
    `})};var f,m,v;i.parameters={...i.parameters,docs:{...(f=i.parameters)==null?void 0:f.docs,source:{originalSource:`{
  render: () => ({
    components: {
      UeBadge
    },
    template: \`
      <div style="display: flex; flex-wrap: wrap; gap: 10px;">
        <UeBadge variant="brand">$0 Delivery Fee</UeBadge>
        <UeBadge variant="brand" tone="solid">New</UeBadge>
        <UeBadge variant="success">Delivered</UeBadge>
        <UeBadge variant="warning">Preparing</UeBadge>
        <UeBadge variant="info">Out for delivery</UeBadge>
        <UeBadge variant="danger">Spicy</UeBadge>
        <UeBadge variant="neutral">Vegetarian</UeBadge>
      </div>
    \`
  })
}`,...(v=(m=i.parameters)==null?void 0:m.docs)==null?void 0:v.source}}};var U,y,h;r.parameters={...r.parameters,docs:{...(U=r.parameters)==null?void 0:U.docs,source:{originalSource:`{
  render: () => ({
    components: {
      UeChip
    },
    setup: () => ({
      selected: ref('offers')
    }),
    template: \`
      <div style="display: flex; flex-wrap: wrap; gap: 10px;">
        <UeChip :active="selected === 'offers'" @click="selected = 'offers'">Offers</UeChip>
        <UeChip :active="selected === 'under30'" @click="selected = 'under30'">Under 30 mins</UeChip>
        <UeChip :active="selected === 'rating'" @click="selected = 'rating'">Rating 4.5+</UeChip>
        <UeChip :active="selected === 'veg'" @click="selected = 'veg'" :count="4">Vegetarian</UeChip>
      </div>
    \`
  })
}`,...(h=(y=r.parameters)==null?void 0:y.docs)==null?void 0:h.source}}};var B,C,_;l.parameters={...l.parameters,docs:{...(B=l.parameters)==null?void 0:B.docs,source:{originalSource:`{
  render: () => ({
    components: {
      UeRating
    },
    template: \`
      <div style="display: flex; gap: 16px; align-items: center;">
        <UeRating :value="4.8" />
        <UeRating :value="4.9" :count="1540" />
        <UeRating :value="4.6" :count="980" variant="inline" />
      </div>
    \`
  })
}`,...(_=(C=l.parameters)==null?void 0:C.docs)==null?void 0:_.source}}};const M=["Badges","FilterChips","Ratings"];export{i as Badges,r as FilterChips,l as Ratings,M as __namedExportsOrder,A as default};
