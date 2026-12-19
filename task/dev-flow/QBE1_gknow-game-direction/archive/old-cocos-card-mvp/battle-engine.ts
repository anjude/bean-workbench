export type Side = 0 | 1;
export type Difficulty = 'easy' | 'normal' | 'hard' | 'hell';
export const difficultyNames: Record<Difficulty, string> = { easy: '简单', normal: '普通', hard: '困难', hell: '地狱' };
const botIntervals: Record<Difficulty, number> = { easy: 6, normal: 4, hard: 3, hell: 2 };
export interface Card { name: string; cost: number; hp: number; attack: number; defense: number; range: number; interval: number; speed: number; cooldown: number; color: string }
export const cards: Card[] = [
    { name: '冲锋鹅', cost: 3, hp: 180, attack: 35, defense: 3, range: .05, interval: 1, speed: .08, cooldown: 3, color: '#F1BD52' },
    { name: '盾牌鹅', cost: 4, hp: 360, attack: 20, defense: 10, range: .05, interval: 1.2, speed: .05, cooldown: 5, color: '#75A9D0' },
    { name: '投弹鹅', cost: 5, hp: 130, attack: 50, defense: 0, range: .25, interval: 1.5, speed: .05, cooldown: 6, color: '#D98668' },
];
export interface Unit { id: number; side: Side; lane: number; card: number; hp: number; pos: number; timer: number; target: number; hurt: number }
export class Battle {
    hp = [1000, 1000]; gold = [5, 5]; cooldown = [[0, 0, 0], [0, 0, 0]]; units: Unit[] = [];
    elapsed = 0; result: 'win' | 'lose' | 'draw' | null = null;
    baseFlash = [0, 0]; baseHurt = [0, 0]; baseShotTarget = [-1, -1];
    combatEvents = 0; baseHurtEvents = 0;
    /** Each side advances its own timer; regeneration pauses at the cap. */
    goldProgress = [0, 0];
    constructor(public difficulty: Difficulty = 'easy') {}
    private botTime = 0; private botLane = 0; private id = 0; private baseTimer = [0, 0]; private baseTarget = [-1, -1];
    deploy(side: Side, card: number, lane: number): boolean {
        const c = cards[card];
        if (this.result || !c || lane < 0 || lane > 2 || this.gold[side] < c.cost || this.cooldown[side][card] > 0) return false;
        this.gold[side] -= c.cost; this.cooldown[side][card] = c.cooldown;
        this.units.push({ id: ++this.id, side, lane, card, hp: c.hp, pos: side === 0 ? 0 : 1, timer: 0, target: -1, hurt: 0 });
        return true;
    }
    step(dt: number): void {
        if (this.result) return;
        this.elapsed += dt; this.botTime += dt;
        for (let i = 0; i < 2; i++) this.baseFlash[i] = Math.max(0, this.baseFlash[i] - dt);
        for (let i = 0; i < 2; i++) this.baseHurt[i] = Math.max(0, this.baseHurt[i] - dt);
        for (const side of [0, 1] as Side[]) {
            if (this.gold[side] >= 10) { this.goldProgress[side] = 0; continue; }
            this.goldProgress[side] += dt;
            while (this.goldProgress[side] >= 1 - 1e-6 && this.gold[side] < 10) {
                this.goldProgress[side] -= 1;
                this.gold[side]++;
            }
            if (this.gold[side] >= 10) this.goldProgress[side] = 0;
        }
        for (const side of [0, 1] as Side[]) for (let i = 0; i < cards.length; i++) this.cooldown[side][i] = Math.max(0, this.cooldown[side][i] - dt);
        const botInterval = botIntervals[this.difficulty];
        if (this.botTime >= botInterval - 1e-6) { this.botTime = 0; this.bot(); }
        const damage = new Map<number, number>(); const baseDamage = [0, 0];
        for (const u of this.units) {
            const c = cards[u.card]; u.timer = Math.max(0, u.timer - dt); u.hurt = Math.max(0, u.hurt - dt);
            const enemies = this.units.filter(e => e.side !== u.side && e.lane === u.lane && (u.side === 0 ? e.pos >= u.pos : e.pos <= u.pos)).sort((a,b) => Math.abs(a.pos-u.pos)-Math.abs(b.pos-u.pos) || a.id-b.id);
            const target = enemies[0]; const distance = target ? Math.abs(target.pos-u.pos) : 2; const baseDistance = u.side === 0 ? 1-u.pos : u.pos;
            const targetId = target && distance <= c.range ? target.id : baseDistance <= c.range ? -2 : -1;
            if (targetId === -1) { u.target = -1; u.pos = Math.max(0, Math.min(1, u.pos + (u.side === 0 ? 1 : -1) * c.speed * dt)); continue; }
            u.target = targetId;
            if (u.timer <= 0) { u.timer = c.interval; if (targetId === -2) baseDamage[1-u.side] += c.attack; else { this.combatEvents++; damage.set(targetId, (damage.get(targetId) || 0) + Math.max(1, c.attack - cards[target.card].defense)); } }
        }
        for (const side of [0, 1] as Side[]) {
            this.baseTimer[side] = Math.max(0, this.baseTimer[side]-dt);
            const target = this.units.filter(u => u.side !== side && (side === 0 ? u.pos <= .15 : u.pos >= .85)).sort((a,b) => (side === 0 ? a.pos-b.pos : b.pos-a.pos) || a.id-b.id)[0];
            if (!target) { this.baseTarget[side] = -1; continue; }
            this.baseTarget[side] = target.id;
            if (this.baseTimer[side] <= 0) { this.baseTimer[side] = 1; this.baseFlash[side] = .3; this.baseShotTarget[side] = target.id; damage.set(target.id, (damage.get(target.id) || 0) + Math.max(1, 30-cards[target.card].defense)); }
        }
        for (const u of this.units) { const hit = damage.get(u.id) || 0; u.hp -= hit; if (hit > 0) u.hurt = .3; }
        this.units = this.units.filter(u => u.hp > 0);
        for (let i = 0; i < 2; i++) { this.hp[i] = Math.max(0, this.hp[i] - baseDamage[i]); if (baseDamage[i] > 0) this.baseHurt[i] = .3; }
        if (baseDamage[0] > 0 || baseDamage[1] > 0) this.baseHurtEvents++;
        if (!this.hp[0] || !this.hp[1] || this.elapsed >= 180) this.result = this.hp[0] === this.hp[1] ? 'draw' : this.hp[0] > this.hp[1] ? 'win' : 'lose';
    }
    private bot(): void {
        // 只在有单位接近基地且该路缺少防守时紧急回防；其他时候轮流进攻三路。
        const threats = this.units.filter(u => u.side === 0 && u.pos >= .7 && !this.units.some(ally => ally.side === 1 && ally.lane === u.lane))
            .sort((a,b) => b.pos-a.pos || a.lane-b.lane);
        const lane = threats.length ? threats[0].lane : this.botLane;
        const available = cards.map((c,i) => i).filter(i => this.gold[1] >= cards[i].cost && this.cooldown[1][i] <= 0).sort((a,b) => cards[b].cost-cards[a].cost || a-b);
        if (available.length && this.deploy(1, available[0], lane)) this.botLane = (lane + 1) % 3;
    }
}
