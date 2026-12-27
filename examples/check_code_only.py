"""CPU smoke test for the upstream Code as Pixels tensor renderer, no model weights."""

import torch
from code_as_pixels.ti2i.renderer import render_unified_4knob


def check():
    # A 4x4 mask on an 8x8 grid, broadcast over all four channels.
    source = torch.zeros((1, 4, 8, 8), device="cpu")
    draft = torch.ones_like(source)
    mask = torch.zeros_like(source[:, :1])
    mask[..., 2:6, 2:6] = 1
    for local in (True, False):
        # No backbone is provided. Entering a model-dependent path must fail.
        output, nfe = render_unified_4knob(
            bb=None, zsrc=source, zdraft=draft, m=mask,
            cond_src=None, cond_tar={}, sig=[], seed=0,
            cfg={"mode": "code_only"}, is_local=local,
        )
        expected = mask.expand_as(source) if local else draft
        if nfe != 0 or not torch.equal(output, expected):
            raise AssertionError(f"Unexpected code_only output (local={local}, nfe={nfe})")
        changed = int((output != source).sum())
        print(f"local={local}  nfe={nfe}  changed tensor elements={changed}")


if __name__ == "__main__":
    check()
