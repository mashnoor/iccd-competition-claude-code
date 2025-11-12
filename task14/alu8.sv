module alu8 (
    input  wire clk,
    input  wire rst_n,
    input  wire [7:0] a,
    input  wire [7:0] b,
    input  wire [2:0] op,
    output reg  [7:0] result
);
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            result <= 8'd0;
        end else begin
            case (op)
                3'd0: result <= a + b;
                3'd1: result <= a - b;
                3'd2: result <= a & b;
                3'd3: result <= a | b;
                3'd4: result <= a ^ b;
                3'd5: result <= a << 1;
                3'd6: result <= a >> 1;
                default: result <= 8'd0;
            endcase
        end
    end
endmodule
