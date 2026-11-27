"""After-tax expected value of buying an event contract. Not tax advice: a model with settings.

Why taxes matter more than a flat haircut: if losing bets are not deductible at the same rate that
winning bets are taxed, a series of wins and losses that breaks even before tax loses money after
tax. That raises the probability you need to profit, and can turn a "riskless" cross-venue arbitrage
(one leg must win, the other must lose) into a guaranteed loss.

Treatments (whether prediction-market contracts are gambling or capital assets is unsettled; the
IRS has issued no specific guidance, so this is a setting):

  gambling   Winnings (payout minus cost) taxed as ordinary income, federal + state.
             Federal: losses deductible only if you itemize, only up to your gambling winnings, and
             from tax year 2026 only 90% of them (IRC 165(d) as amended by the 2025 OBBBA, s.70114).
             Connecticut: gambling losses are not deductible at all (DRS IP 2011(27)), so the state
             taxes every winning bet with no offset.
  capital    Gains and losses net against each other (short-term capital gains rates = ordinary
             rates), so a loss saves as much tax as a gain costs. Taxes just scale EV by (1 - rate).
  1256       Like capital, but federal rate is blended 60% long-term / 40% short-term (Section 1256
             contracts). State still taxes the net at its rate.
  none       Pre-tax.

The per-bet numbers are marginal: they assume that over the year you have enough gambling winnings
to use the federal loss deduction (otherwise extra losses save nothing and it's worse still).
"""
from __future__ import annotations

from dataclasses import dataclass

# Example defaults: 35% federal bracket, itemizing, Connecticut (a state that taxes gambling winnings with
# no loss deduction). Override on the CLI or with the TAX_* environment variables in report.py.
DEFAULT_FED = 0.35
DEFAULT_STATE = 0.0699
DEFAULT_TREATMENT = "gambling"
FED_LOSS_SHARE = 0.90     # share of gambling losses deductible federally from 2026
STATE_LOSS_SHARE = 0.0    # Connecticut: gambling losses not deductible
DEFAULT_LTCG = 0.20       # long-term capital gains rate for the 1256 blend


@dataclass
class Tax:
    treatment: str = DEFAULT_TREATMENT
    fed: float = DEFAULT_FED
    state: float = DEFAULT_STATE
    itemize: bool = True
    fed_loss_share: float = FED_LOSS_SHARE
    state_loss_share: float = STATE_LOSS_SHARE
    ltcg: float = DEFAULT_LTCG

    @property
    def win_rate(self) -> float:
        """Tax on each dollar of profit from a winning contract."""
        if self.treatment == "none":
            return 0.0
        if self.treatment == "1256":
            return 0.6 * self.ltcg + 0.4 * self.fed + self.state
        return self.fed + self.state

    @property
    def loss_rate(self) -> float:
        """Tax saved on each dollar lost on a losing contract."""
        t = self.treatment
        if t == "none":
            return 0.0
        if t in ("capital", "1256"):
            return self.win_rate
        fed = self.fed * self.fed_loss_share if self.itemize else 0.0
        return fed + self.state * self.state_loss_share

    def ev(self, q: float, cost: float) -> float:
        """After-tax expected profit per contract bought at `cost` (fees included) with win probability q."""
        return q * (1 - cost) * (1 - self.win_rate) - (1 - q) * cost * (1 - self.loss_rate)

    def breakeven(self, cost: float) -> float:
        """Win probability needed for zero after-tax EV at this cost."""
        win, loss = (1 - cost) * (1 - self.win_rate), cost * (1 - self.loss_rate)
        return loss / (win + loss)

    def arb(self, cost_a: float, cost_b: float) -> tuple[float, float]:
        """After-tax profit in each outcome of holding both sides (A wins, B wins)."""
        w, l = 1 - self.win_rate, 1 - self.loss_rate
        return ((1 - cost_a) * w - cost_b * l, (1 - cost_b) * w - cost_a * l)

    def describe(self) -> str:
        if self.treatment == "none":
            return "taxes: off (pre-tax)"
        s = (f"taxes: {self.treatment} treatment, wins taxed {self.win_rate:.1%}, losses save {self.loss_rate:.1%}")
        if self.treatment == "gambling":
            s += (f" (federal {self.fed:.0%} x {self.fed_loss_share:.0%} deductible"
                  f"{'' if self.itemize else ', not itemizing so 0'}; state {self.state:.2%}, "
                  f"losses {'not ' if not self.state_loss_share else ''}deductible)")
        return s

    def table(self, prices=(0.20, 0.35, 0.50, 0.65, 0.80)) -> str:
        cells = "  ".join(f"{p:.2f}: need {self.breakeven(p):.1%} (+{(self.breakeven(p) - p) * 100:.1f}pt)" for p in prices)
        return "break-even win probability by cost: " + cells
