const o={globalTypes:{theme:{name:"Theme",description:"Global theme for Uber Eats Design System",defaultValue:"dark",toolbar:{icon:"circlehollow",items:[{value:"dark",title:"Dark Mode",icon:"moon"},{value:"light",title:"Light Mode",icon:"sun"}],dynamicTitle:!0}}},decorators:[(e,t)=>{const a=t.globals.theme||"dark";return document.documentElement.setAttribute("data-theme",a),{components:{story:e},template:`
          <div style="padding: 28px; min-height: 180px; background: var(--ue-bg-canvas); color: var(--ue-text-primary); font-family: var(--ue-font-sans);">
            <story />
          </div>
        `}}],parameters:{layout:"fullscreen",controls:{matchers:{color:/(background|color)$/i,date:/Date$/i}},backgrounds:{disable:!0}}};export{o as default};
