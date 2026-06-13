variable "aws_region" {
  type    = string
  default = "us-east-1"
}

variable "aws_profile" {
  type    = string
  default = "terraform"
}

variable "project_name" {
  type    = string
  default = "mlops-train-automation"
}

variable "github_owner" {
  type    = string
  default = "max-ilnytskyi"
}

variable "github_repo" {
  type    = string
  default = "goit-mlops-10"
}

variable "github_branch" {
  type    = string
  default = "lesson-10"
}