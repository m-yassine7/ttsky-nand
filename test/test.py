import cocotb
from cocotb.triggers import Timer

@cocotb.test()
async def test_project(dut):

    dut.ena.value = 1
    dut.clk.value = 0
    dut.rst_n.value = 1
    dut.uio_in.value = 0

    for a, b, expected in [
        (0, 0, 1),
        (0, 1, 1),
        (1, 0, 1),
        (1, 1, 0)
    ]:
        dut.ui_in.value = a | (b << 1)

        await Timer(100, unit="ns")

        assert int(dut.uo_out.value) == expected

        dut._log.info(
            f"A={a}, B={b}, Y={expected}: PASS"
        )

    dut._log.info("All NAND test cases passed.")
