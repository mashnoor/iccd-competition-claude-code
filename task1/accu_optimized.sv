`timescale 1ns/1ns
module accu(
    input               clk,
    input               rst_n,
    input       [7:0]   data_in,
    input               valid_in,

    output  reg         valid_out,
    output  reg [9:0]   data_out
);

   // Control
   reg  [1:0] count;
   wire       add_cnt;
   wire       end_cnt;

   assign add_cnt = (!valid_out) | valid_in;
   assign end_cnt = add_cnt && (count == 2'd3);

   always @(posedge clk or negedge rst_n) begin
       if (!rst_n)                   count <= 2'd0;
       else if (end_cnt)             count <= 2'd0;
       else if (add_cnt)             count <= count + 2'd1;
   end

   // Datapath
   wire [9:0] din_zext = {2'b00, data_in};

   always @(posedge clk or negedge rst_n) begin
      if (!rst_n) begin
        data_out <= 10'd0;
      end
      else if (add_cnt && (count == 2'd0)) begin
          data_out <= din_zext;
      end
      else if (add_cnt) begin
          data_out <= data_out + din_zext;
      end
   end

   // Valid pulse generation
   always @(posedge clk or negedge rst_n) begin
       if (!rst_n)         valid_out <= 1'b0;
       else if (end_cnt)   valid_out <= 1'b1;
       else                valid_out <= 1'b0;
   end

endmodule
