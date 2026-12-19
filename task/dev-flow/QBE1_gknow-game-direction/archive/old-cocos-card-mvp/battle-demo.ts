import { _decorator, AudioClip, AudioSource, Color, Component, Graphics, Label, Node, UITransform, Sprite, SpriteFrame, Texture2D, resources, view, game, Game } from 'cc';
import { Battle, cards, Difficulty, difficultyNames } from './battle-engine';
const { ccclass } = _decorator;
@ccclass('BattleDemo')
export class BattleDemo extends Component {
    private battle = new Battle(); private page: 'home' | 'battle' | 'result' = 'home'; private selected = -1;
    private root?: Node; private accumulator = 0; private renderTime = 0; private paused = false;
    private w = 720; private h = 1280;
    private field?: SpriteFrame; private homeArt?: SpriteFrame; private arena?: SpriteFrame; private goose?: SpriteFrame; private tower?: SpriteFrame; private unitArt: (SpriteFrame | undefined)[] = [];
    private sound?: AudioSource; private sounds: Record<string, AudioClip> = {};
    private difficulty: Difficulty = 'easy'; private difficultyMenu = false; private combatEvents = 0; private baseHurtEvents = 0; private combatSoundAt = -10; private baseSoundAt = -10;
    protected onLoad(): void {
        this.page = 'home'; this.selected = -1; this.sound = this.node.addComponent(AudioSource);
        game.on(Game.EVENT_HIDE, this.hide, this); game.on(Game.EVENT_SHOW, this.show, this); view.on('canvas-resize', this.draw, this); this.draw();
        resources.load('battle/field/texture', Texture2D, (err, texture) => { if (!err && this.isValid) { this.field = new SpriteFrame(); this.field.texture = texture; this.draw(); } });
        resources.load('battle/home/texture', Texture2D, (err, texture) => { if (!err && this.isValid) { this.homeArt = new SpriteFrame(); this.homeArt.texture = texture; this.draw(); } });
        resources.load('battle/arena/texture', Texture2D, (err, texture) => { if (!err && this.isValid) { this.arena = new SpriteFrame(); this.arena.texture = texture; this.draw(); } });
        resources.load('battle/tower/texture', Texture2D, (err, texture) => { if (!err && this.isValid) { this.tower = new SpriteFrame(); this.tower.texture = texture; this.draw(); } });
        resources.load('battle/goose/texture', Texture2D, (err, texture) => { if (!err && this.isValid) { this.goose = new SpriteFrame(); this.goose.texture = texture; this.draw(); } });
        ['charge','shield','bomb'].forEach((name, i) => resources.load(`battle/${name}/texture`, Texture2D, (err, texture) => {
            if (!err && this.isValid) { const frame = new SpriteFrame(); frame.texture = texture; this.unitArt[i] = frame; this.draw(); }
        }));
        ['tap','deploy','hit','win','clash','base-impact'].forEach(name => resources.load(`battle/sounds/${name}`, AudioClip, (err, clip) => { if (!err && this.isValid) this.sounds[name] = clip; }));
    }
    protected onDestroy(): void { game.off(Game.EVENT_HIDE, this.hide, this); game.off(Game.EVENT_SHOW, this.show, this); view.off('canvas-resize', this.draw, this); }
    private hide(): void { this.paused = true; this.accumulator = 0; }
    private show(): void { this.paused = false; }
    protected update(dt: number): void {
        if (this.page !== 'battle' || this.paused) return;
        this.accumulator += Math.min(dt, .2);
        while (this.accumulator >= .05) { this.battle.step(.05); this.accumulator -= .05; }
        const now = this.battle.elapsed;
        if (this.battle.combatEvents !== this.combatEvents) { this.combatEvents = this.battle.combatEvents; if (now - this.combatSoundAt >= 1.2) { this.play('clash', .16); this.combatSoundAt = now; } }
        if (this.battle.baseHurtEvents !== this.baseHurtEvents) { this.baseHurtEvents = this.battle.baseHurtEvents; if (now - this.baseSoundAt >= .8) { this.play('base-impact', .25); this.baseSoundAt = now; } }
        if (this.battle.result) { this.page = 'result'; this.selected = -1; this.play('win'); this.draw(); return; }
        this.renderTime += dt; if (this.renderTime >= 1 / 24) { this.renderTime = 0; this.draw(); }
    }
    private play(name: string, volume = .35): void { if (this.sounds[name] && this.sound) this.sound.playOneShot(this.sounds[name], volume); }
    private startMatch(): void { this.play('tap'); this.battle = new Battle(this.difficulty); this.selected = -1; this.difficultyMenu = false; this.combatEvents = 0; this.baseHurtEvents = 0; this.combatSoundAt = -10; this.baseSoundAt = -10; this.accumulator = 0; this.page = 'battle'; this.draw(); }
    private box(parent: Node, name: string, x: number, y: number, w: number, h: number, color: string, text = '', size = 26, click?: () => void): Node {
        const n = new Node(name); parent.addChild(n); n.layer = this.node.layer; n.setPosition(x + w/2, y + h/2);
        n.addComponent(UITransform).setContentSize(w,h); const g = n.addComponent(Graphics); g.fillColor = Color.fromHEX(new Color(),color); g.roundRect(-w/2,-h/2,w,h,Math.min(12, Math.max(0,w/2), Math.max(0,h/2))); g.fill();
        if (text) { const labelNode = new Node('文字'); n.addChild(labelNode); labelNode.layer = n.layer; labelNode.addComponent(UITransform).setContentSize(w-8,h); const l = labelNode.addComponent(Label); l.string = text; l.fontSize = size; l.lineHeight = size+5; l.color = Color.fromHEX(new Color(),'#26383A'); l.horizontalAlign = Label.HorizontalAlign.CENTER; l.verticalAlign = Label.VerticalAlign.CENTER; }
        if (click) n.on(Node.EventType.TOUCH_START, (event: any) => { event.propagationStopped = true; click(); }, this); return n;
    }
    private picture(parent: Node, name: string, frame: SpriteFrame | undefined, x: number, y: number, w: number, h: number, tint = '#FFFFFF', flip = false): void {
        if (!frame) return;
        const n = new Node(name); parent.addChild(n); n.layer = this.node.layer; n.setPosition(x+w/2,y+h/2); n.addComponent(UITransform).setContentSize(w,h);
        const sprite = n.addComponent(Sprite); sprite.sizeMode = Sprite.SizeMode.CUSTOM; sprite.spriteFrame = frame; sprite.color = Color.fromHEX(new Color(), tint);
        if (flip) n.setScale(-1,1,1);
    }
    private line(parent: Node, x1: number, y1: number, x2: number, y2: number, color: string): void {
        const n = new Node('基地攻击'); parent.addChild(n); n.layer = this.node.layer; n.addComponent(UITransform).setContentSize(this.w,this.h);
        const g = n.addComponent(Graphics); g.strokeColor = Color.fromHEX(new Color(), color); g.lineWidth = 4;
        g.moveTo(x1,y1); g.lineTo(x2,y2); g.stroke();
    }
    private text(parent: Node, value: string, x: number, y: number, w: number, h: number, size: number, color: string, align = Label.HorizontalAlign.CENTER): void {
        const n = new Node('文字'); parent.addChild(n); n.layer = this.node.layer; n.setPosition(x+w/2,y+h/2);
        n.addComponent(UITransform).setContentSize(w,h); const label = n.addComponent(Label);
        label.string = value; label.fontSize = size; label.lineHeight = size+4; label.color = Color.fromHEX(new Color(),color);
        label.horizontalAlign = align; label.verticalAlign = Label.VerticalAlign.CENTER;
    }
    private displayText(parent: Node, value: string, x: number, y: number, w: number, h: number, size: number, color: string, outline: string): void {
        const n = new Node('标题文字'); parent.addChild(n); n.layer = this.node.layer; n.setPosition(x+w/2,y+h/2);
        n.addComponent(UITransform).setContentSize(w,h); const label = n.addComponent(Label); label.string = value;
        label.fontSize = size; label.lineHeight = size+6; label.color = Color.fromHEX(new Color(),color); label.isBold = true;
        label.enableOutline = true; label.outlineColor = Color.fromHEX(new Color(),outline); label.outlineWidth = Math.max(2,size*.055);
        label.horizontalAlign = Label.HorizontalAlign.CENTER; label.verticalAlign = Label.VerticalAlign.CENTER;
    }
    private drawDifficulty(root: Node, w: number, h: number): void {
        const x=w*.045, y=h*.91, width=w*.30, height=h*.042;
        this.box(root,'难度选择',x,y,width,height,'#F9E6B9',`难度：${difficultyNames[this.difficulty]} ▾`,Math.min(22,w*.03),()=>{this.difficultyMenu=!this.difficultyMenu;this.draw();});
        if (this.difficultyMenu) {
            const options: Difficulty[] = ['easy','normal','hard','hell'];
            options.forEach((level,i)=>this.box(root,`难度${difficultyNames[level]}`,x,y-height*(i+1),width,height,level===this.difficulty?'#F8C96D':'#FFF3D4',difficultyNames[level],Math.min(22,w*.03),()=>{this.difficulty=level;this.battle.difficulty=level;this.difficultyMenu=false;this.play('tap');this.draw();}));
        }
    }
    private draw(): void {
        if (this.root?.isValid) { this.root.active = false; this.root.destroy(); }
        const visible = view.getVisibleSize(); this.w = visible.width || 720; this.h = visible.height || 1280;
        const root = new Node('对战画面'); this.node.addChild(root); root.layer = this.node.layer; root.setPosition(-this.w/2,-this.h/2); this.root = root;
        const w = this.w, h = this.h; this.box(root,'背景',0,0,w,h,'#E9F0D9'); this.picture(root,'田园背景',this.field,0,0,w,h);
        if (this.page === 'home') {
            this.picture(root,'首页场景',this.homeArt,0,0,w,h);
            this.box(root,'标题阴影',w*.075,h*.728,w*.85,h*.105,'#553020');
            this.box(root,'标题牌',w*.083,h*.735,w*.834,h*.095,'#A45C2F');
            this.box(root,'标题内框',w*.095,h*.745,w*.81,h*.075,'#EAAA4A');
            this.displayText(root,'疯狂大鹅',w*.08,h*.741,w*.84,h*.082,Math.min(60,w*.085),'#FFF0B5','#783619');
            this.picture(root,'鹅角色',this.goose,w*.16,h*.30,w*.68,h*.40);
            this.text(root,'三路布阵 · 选卡部署 · 击破敌方基地',w*.08,h*.245,w*.84,h*.042,Math.min(24,w*.034),'#FFF7D8');
            this.box(root,'开始按钮阴影',w*.125,h*.112,w*.75,h*.097,'#713318');
            this.box(root,'开始按钮边框',w*.13,h*.119,w*.74,h*.091,'#B74A17');
            this.box(root,'开始',w*.138,h*.127,w*.724,h*.075,'#F68C20','',30,()=>this.startMatch());
            this.displayText(root,'开始对战',w*.14,h*.13,w*.72,h*.066,Math.min(39,w*.055),'#FFF5D7','#793819'); this.drawDifficulty(root,w,h); return;
        }
        if (this.page === 'result') {
            const title = this.battle.result === 'win' ? '胜利' : this.battle.result === 'lose' ? '失败' : '平局';
            this.box(root,'结果',w*.12,h*.72,w*.76,h*.10,'#93472A');
            this.displayText(root,title,w*.12,h*.72,w*.76,h*.10,Math.min(62,w*.09),'#FFF2C7','#7C351D');
            this.picture(root,'鹅角色',this.goose,w*.29,h*.48,w*.42,h*.23);
            this.box(root,'血量',w*.12,h*.36,w*.76,h*.11,'#FFF8E6',`我方基地  ${Math.ceil(this.battle.hp[0])}\n对方基地  ${Math.ceil(this.battle.hp[1])}`,Math.min(27,w*.038));
            this.box(root,'重玩',w*.16,h*.23,w*.68,h*.085,'#F6AE42','再来一局',Math.min(34,w*.048),()=>this.startMatch());
            this.box(root,'返回',w*.16,h*.13,w*.68,h*.075,'#FFF8E6','返回首页',Math.min(27,w*.04),()=>{this.page='home';this.draw();}); return;
        }
        // One shared horizontal grid keeps the bases, lanes, resource bar and cards aligned.
        const left = w*.045, contentW = w*.91, gap = w*.012;
        const top = h*.72, bottom = h*.415, laneH = top-bottom, laneW = (contentW-gap*2)/3;
        this.box(root,'战场底色',0,0,w,h,'#73A941');
        this.picture(root,'三条赛道',this.arena,left-w*.02,bottom-h*.035,contentW+w*.04,laneH+h*.07);
        this.picture(root,'敌方城堡',this.tower,w*.395,h*.72,w*.21,h*.11,this.battle.baseHurt[1]>0?'#FF4030':'#FFB0A0');
        this.picture(root,'我方城堡',this.tower,w*.395,h*.315,w*.21,h*.10,this.battle.baseHurt[0]>0?'#FF4030':'#FFFFFF');
        const seconds = Math.floor(this.battle.elapsed + 1e-6);
        this.box(root,'对局时长',w*.68,h*.91,w*.275,h*.042,'#F9E6B9',`${Math.floor(seconds/60)}:${String(seconds%60).padStart(2,'0')}`,Math.min(22,w*.03));
        const base = (side: 0 | 1, y: number) => {
            const enemy = side===1, hp = this.battle.hp[side], accent = enemy?'#CF6257':'#508EAD';
            this.box(root,'基地底',left,y,contentW,h*.052,'#593B29');
            this.box(root,'基地标识',left+w*.012,y+h*.008,w*.058,h*.036,this.battle.baseFlash[side]>0?'#F4C35D':accent,enemy?'敌':'我',Math.min(20,w*.029));
            this.text(root,enemy?'对方基地':'我方基地',left+w*.085,y+h*.023,w*.25,h*.021,Math.min(22,w*.03),'#FFF6DA',Label.HorizontalAlign.LEFT);
            this.text(root,`${Math.ceil(hp)} / 1000`,left+contentW-w*.25,y+h*.023,w*.23,h*.021,Math.min(20,w*.028),'#FFF6DA',Label.HorizontalAlign.RIGHT);
            const bx=left+w*.085, bw=contentW-w*.11;
            this.box(root,'基地血条底',bx,y+h*.008,bw,h*.008,'#302B25');
            if (hp>0) this.box(root,'基地血条',bx,y+h*.008,bw*hp/1000,h*.008,accent);
        };
        base(1,h*.835); base(0,h*.26);
        const positions = new Map<number, {x: number; y: number}>();
        for (let i=0;i<3;i++) {
            const x = left+i*(laneW+gap);
            this.box(root,'赛道',x,bottom,laneW,laneH,this.selected >= 0 ? '#FFE69B99' : '#FFFFFF00','',20,()=>{if(this.selected >= 0 && this.battle.deploy(0,this.selected,i)){this.play('deploy');this.selected=-1;this.draw();}});
            const laneUnits = this.battle.units.filter(v=>v.lane===i).sort((a,b)=>a.pos-b.pos || a.id-b.id);
            const uh = Math.min(90,laneH*.15), uw = Math.min(laneW*.64,uh*.8);
            const spacing = Math.min(uh*.54, (laneH-uh)/Math.max(1,laneUnits.length-1));
            const ys: number[] = [];
            laneUnits.forEach((u,j) => { const ideal = bottom+u.pos*(laneH-uh); ys[j] = Math.max(ideal,j ? ys[j-1]+spacing : bottom); });
            if (ys.length && ys[ys.length-1]>top-uh) { ys[ys.length-1]=top-uh; for(let j=ys.length-2;j>=0;j--) ys[j]=Math.min(ys[j],ys[j+1]-spacing); }
            for (let j=0;j<laneUnits.length;j++) {
                const u=laneUnits[j], ux = x+(laneW-uw)/2, y=ys[j];
                positions.set(u.id,{x:ux+uw/2,y:y+uh/2});
                this.picture(root,'单位鹅',this.unitArt[u.card] || this.goose,ux,y,uw,uh,u.hurt>0?'#FF4545':u.side===0?'#FFFFFF':'#FFB5A0',u.side===1);
                this.box(root,'单位血条底',ux+uw*.08,y+uh*.91,uw*.84,Math.max(5,h*.005),'#4B5148');
                this.box(root,'单位血条',ux+uw*.08,y+uh*.91,uw*.84*Math.max(0,u.hp)/cards[u.card].hp,Math.max(5,h*.005),u.side===0?'#56A9CF':'#E56855');
            }
        }
        for (const side of [0,1]) if (this.battle.baseFlash[side] > 0) {
            const target = positions.get(this.battle.baseShotTarget[side]);
            if (target) this.line(root,left+w*.045,side===0?h*.29:h*.83,target.x,target.y,side===0?'#4CA5DA':'#E77952');
        }
        this.box(root,'操作底',left,h*.036,contentW,h*.205,'#65402B');
        this.text(root,'金币',left+w*.018,h*.201,w*.12,h*.025,Math.min(22,w*.03),'#FFF1C2',Label.HorizontalAlign.LEFT);
        this.text(root,`${this.battle.gold[0]} / 10  +1/秒`,left+w*.15,h*.201,w*.23,h*.025,Math.min(20,w*.028),'#FFF1C2',Label.HorizontalAlign.LEFT);
        this.box(root,'金币背景',left+w*.34,h*.207,contentW-w*.36,h*.014,'#312D25');
        if (this.battle.gold[0]>0 || this.battle.goldProgress[0]>0) this.box(root,'金币进度',left+w*.34,h*.207,(contentW-w*.36)*(this.battle.gold[0]+this.battle.goldProgress[0])/10,h*.014,'#F5B436');
        for (let i=0;i<cards.length;i++) {
            const c=cards[i], cd=this.battle.cooldown[0][i], enabled=cd<=0 && this.battle.gold[0]>=c.cost;
            const roles=['快速突击','高血量前排','远程投弹'];
            const x=left+w*.012+i*(laneW+gap), y=h*.068, cw=laneW-w*.024, ch=h*.122;
            this.box(root,'卡牌边框',x,y,cw,ch,this.selected===i?'#F4AC31':'#68442A','',20,()=>{ if(enabled){this.play('tap');this.selected=this.selected===i?-1:i;this.draw();} });
            this.box(root,'卡牌底',x+3,y+3,cw-6,ch-6,enabled?'#FFF4D4':'#D8D0B8','',20,()=>{ if(enabled){this.play('tap');this.selected=this.selected===i?-1:i;this.draw();} });
            this.picture(root,'卡牌鹅',this.unitArt[i] || this.goose,x+cw*.04,y+ch*.37,cw*.43,ch*.56,enabled?'#FFFFFF':'#AAAAAA');
            this.box(root,'费用',x+cw*.57,y+ch*.65,cw*.34,ch*.23,'#F7E3A5',`${c.cost} 金`,Math.min(20,w*.028));
            this.text(root,c.name,x+cw*.04,y+ch*.18,cw*.92,ch*.19,Math.min(21,w*.03),'#354039');
            this.text(root,roles[i],x+cw*.04,y+ch*.03,cw*.92,ch*.16,Math.min(16,w*.023),'#75634B');
            if (cd>0 || !enabled) this.box(root,'卡牌状态遮罩',x+cw*.06,y+ch*.37,cw*.88,ch*.23,'#493B2A99',cd>0?`${cd.toFixed(1)}秒`:'金币不足',Math.min(18,w*.025));
        }
        this.text(root,this.selected>=0?'选择一条赛道部署':'点击卡牌，再点击赛道',left,h*.039,contentW,h*.023,Math.min(19,w*.027),'#FFEBC6');
        this.drawDifficulty(root,w,h);
    }
}
