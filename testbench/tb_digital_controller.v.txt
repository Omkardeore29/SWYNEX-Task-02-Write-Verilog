
`timescale 1ns/1ps

module tb_digital_controller;

    reg reset;
    reg enable;
    reg input_a;
    reg input_b;

    wire output_y;

    reg expected;
    integer i;

    digital_controller dut (
        .reset(reset),
        .enable(enable),
        .input_a(input_a),
        .input_b(input_b),
        .output_y(output_y)
    );

    initial begin

        $display("Starting Testbench");

        for (i = 0; i < 16; i = i + 1) begin

            reset   = i[3];
            enable  = i[2];
            input_a = i[1];
            input_b = i[0];

            expected = (~reset) & enable & input_a & input_b;

            #10;

            if (output_y === expected)
                $display("PASS: reset=%b enable=%b A=%b B=%b Y=%b",
                         reset, enable, input_a, input_b, output_y);
            else
                $display("FAIL: reset=%b enable=%b A=%b B=%b Expected=%b Got=%b",
                         reset, enable, input_a, input_b, expected, output_y);

        end

        $display("Testing Completed");
        $finish;

    end

endmodule
