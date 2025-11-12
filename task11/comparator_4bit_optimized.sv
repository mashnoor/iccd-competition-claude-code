`timescale 1ns/1ns
module comparator_4bit(
    input         clk,
    input         rst_n,
    input  [3:0]  A,
    input  [3:0]  B,
    output reg    A_greater,
    output reg    A_equal,
    output reg    A_less
);

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            A_greater <= 1'b0;
            A_equal   <= 1'b0;
            A_less    <= 1'b0;
        end else begin
            A_greater <= (A > B);
            A_equal   <= (A == B);
            A_less    <= (A < B);
        end
    end

endmodule
